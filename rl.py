# Purpose: optimize faithful direct drawings with the cookbook's image-capable GRPO path.
# Scope: single-turn image environments, metered sampling, and pre-filter variance gates.
import argparse
import asyncio
from dataclasses import dataclass
from unittest.mock import patch

import chz
import numpy as np
import tinker
from tinker.lib.retry_handler import RetryConfig
from tinker_cookbook import checkpoint_utils
from tinker_cookbook.renderers import get_text_content
from tinker_cookbook.rl import train
from tinker_cookbook.rl.rollout_limits import TerminationRewardPolicy
from tinker_cookbook.rl.types import (
    Env,
    EnvGroupBuilder,
    RLDataset,
    RLDatasetBuilder,
    StepResult,
)

from access import MODEL, error_details
from artifacts import ROOT, decision, now, read_record, write_record
from baseline import evaluation_usage
from budget import (
    CFG,
    StopGate,
    block_new_spend,
    charge_rejection,
    check_capacity,
    cost,
    entries,
    reconcile,
    reserve,
)
from gen import target
from pilot import send_once, verify_lock
from prompting import prompt, renderer
from reward import score, training_reward
from sft import GuardTraining, Service, manager_class, storage_guard
from storage import checkpoint_size_basis, inspect_storage


class PixelEnv(Env):
    def __init__(self, record):
        self.record = record

    async def initial_observation(self):
        return prompt(self.record, 256), renderer().get_stop_sequences()

    async def step(self, action, *, extra=None):
        message, _ = renderer().parse_response(action)
        result = score(
            get_text_content(message), target(self.record), self.record["L_ref"]
        )
        finished = result["parse_ok"] and (extra or {}).get("stop_reason") != "length"
        calibration = read_record(ROOT / "evidence/calibration.md")[
            self.record["family"]
        ]
        reward = training_reward(result, len(action), finished, calibration)
        return StepResult(
            reward=reward,
            episode_done=True,
            next_observation=tinker.ModelInput.from_ints([]),
            next_stop_condition=[],
            metrics={
                "F": result["F"],
                "parse_rate": float(result["parse_ok"]),
                "finish_rate": float(finished),
                "output_tokens": len(action),
                "commands": result["L"] or 0,
                "commands_observed": float(result["L"] is not None),
            },
            logs={"icon_id": self.record["id"], "program": get_text_content(message)},
        )


@dataclass
class Group(EnvGroupBuilder):
    record: dict

    async def make_envs(self):
        return [PixelEnv(self.record) for _ in range(CFG["model"]["rl_group_size"])]

    def logging_tags(self):
        return [self.record["family"]]


class Dataset(RLDataset):
    def __init__(self):
        self.records = read_record(ROOT / "data/train.md")
        self.order = np.random.default_rng(1729).permutation(len(self.records))

    def __len__(self):
        return CFG["model"]["rl_max_steps"]

    def get_batch(self, index):
        size = CFG["model"]["rl_groups_per_batch"]
        return [
            Group(self.records[i])
            for i in self.order[index * size : (index + 1) * size]
        ]


@chz.chz
class Builder(RLDatasetBuilder):
    async def __call__(self):
        return Dataset(), None


class Sampler:
    def __init__(self, client, protection):
        self.client, self.protection = client, protection
        client.holder.execute_with_retries = send_once
        original = client._send_asample_request

        async def once(*args, **kwargs):
            try:
                response = await original(*args, **kwargs)
            except tinker.APIStatusError as error:
                error._pixel_miser_submission_rejection = True
                raise
            if response is None:
                raise StopGate("no automatic resubmission on SDK backpressure")
            return response

        client._send_asample_request = once

    def __getattr__(self, name):
        return getattr(self.client, name)

    async def sample(self, prompt, num_samples, sampling_params, **kwargs):
        upper = {
            "prefill": prompt.length * num_samples,
            "sample": sampling_params.max_tokens * num_samples,
        }
        request = reserve("phase3", "cookbook rollout sample", upper, self.protection)
        path = ROOT / f"evidence/outputs/{request}.md"
        try:
            result = await self.client.sample(
                prompt, num_samples, sampling_params, **kwargs
            )
        except Exception as error:
            details = {
                **error_details(error),
                "error_type": type(error).__name__,
                "pre_generation": bool(
                    getattr(error, "_pixel_miser_submission_rejection", False)
                ),
            }
            write_record(
                path,
                {"request_id": request, "diagnostics": details},
                "Preserve redacted rollout failure diagnostics.",
            )
            if (
                details["pre_generation"]
                and details["http_status"]
                and 400 <= details["http_status"] < 500
            ):
                charge_rejection(request, details, str(path.relative_to(ROOT)))
            else:
                block_new_spend()
            raise
        usage = {
            "prefill": prompt.length - result.prompt_cache_hit_tokens,
            "cached_prefill": result.prompt_cache_hit_tokens
            + prompt.length * (num_samples - 1),
            "sample": sum(len(s.tokens) for s in result.sequences),
        }
        write_record(
            path,
            {
                "request_id": request,
                "at": now(),
                "usage": usage,
                "prompt_tokens": prompt.length,
                "image_tokens": [c.length for c in prompt.chunks if c.type == "image"],
                "sequences": [
                    {
                        "tokens": s.tokens,
                        "logprobs": s.logprobs,
                        "stop_reason": s.stop_reason,
                        "sequence_id": s.sequence_id,
                    }
                    for s in result.sequences
                ],
            },
            "Retain SDK rollout tokens, logprobs, and usage before training.",
        )
        reconcile(request, usage, str(path.relative_to(ROOT)))
        return result


class Training(GuardTraining):
    async def save_weights_and_get_sampling_client(self, **kwargs):
        # Sync GRPO waits for every rollout before the update. One mutable target
        # avoids accumulating sampler snapshots; each publish is still logged.
        bound = sampler_size_bound()
        storage_guard("phase3-ephemeral", extra_bytes=2 * bound)
        client = await self.client.save_weights_and_get_sampling_client(
            **kwargs,
            kind="inflight",
            retry_config=RetryConfig(enable_retry_logic=False),
        )
        path = ROOT / "evidence/ephemeral-exports.md"
        rows = read_record(path) if path.exists() else []
        after = inspect_storage()
        rows.append(
            {
                "at": now(),
                "kind": "inflight",
                "sampling_session_id": getattr(client, "sampling_session_id", None),
                "size_bytes": None,
                "reserved_upper_bytes": bound,
                "account_current_bytes": after.get("current_bytes"),
                "basis": "Measured same-model/rank sampler bound; retain one target reservation through the final save, and two during a publish",
            }
        )
        write_record(
            path,
            rows,
            "Log each temporary sampler publication without claiming an unobserved size.",
        )
        if after["status"] != "ok" or after["current_bytes"] + bound > 80_000_000_000:
            raise StopGate(
                "post-export storage is unresolved or exceeds the notification threshold"
            )
        return Sampler(client, self.protection)


def sampler_size_bound():
    own_state = ROOT / "evidence/phase2-checkpoint.md"
    if own_state.exists():
        measured = read_record(own_state).get("sampler_upper_bound_bytes")
        if measured:
            return measured
    basis = read_record(ROOT / "evidence/checkpoint-size-basis.md")
    sizes = [
        r["size_bytes"]
        for r in basis["existing_checkpoints"]
        if r["base_model"] == MODEL
        and r["lora_rank"] == 8
        and r["checkpoint_type"] == "sampler"
        and r["size_bytes"]
    ]
    if not sizes:
        raise StopGate(
            "measure a same-model/rank sampler checkpoint size before RL; temporary sampler size is unresolved"
        )
    return int(np.ceil(max(sizes) * 1.5))


class RLService(Service):
    async def create_training_client_from_state(self, *args, **kwargs):
        return Training(
            await self.client.create_training_client_from_state(*args, **kwargs),
            self.phase,
            self.protection,
        )


def audit_groups(groups):
    rows = []
    for group in groups:
        rewards = group.get_total_rewards()
        transitions = [
            t for trajectory in group.trajectories_G for t in trajectory.transitions
        ]
        rows.append(
            {
                "rewards": rewards,
                "zero_variance": len(set(rewards)) == 1,
                "mean_reward": float(np.mean(rewards)),
                **{
                    key: float(np.mean([t.metrics[key] for t in transitions]))
                    for key in (
                        "F",
                        "parse_rate",
                        "finish_rate",
                        "output_tokens",
                        "commands",
                        "commands_observed",
                    )
                },
            }
        )
    path = ROOT / "evidence/rl-steps.md"
    batches = read_record(path) if path.exists() else []
    summary = {
        "step": len(batches),
        "groups": len(rows),
        "zero_variance_share": float(np.mean([r["zero_variance"] for r in rows])),
        **{
            key: float(np.mean([r[key] for r in rows]))
            for key in (
                "mean_reward",
                "F",
                "parse_rate",
                "finish_rate",
                "output_tokens",
                "commands",
                "commands_observed",
            )
        },
        "group_details": rows,
    }
    batches.append(summary)
    write_record(
        path,
        batches,
        "Measure complete group reward variation before filtering or training.",
    )
    print(summary, flush=True)
    if (
        summary["zero_variance_share"]
        > CFG["analysis"]["zero_variance_stop_share_above"]
    ):
        raise StopGate("most complete rollout groups have zero reward variance")
    return [g for g in groups if len(set(g.get_total_rewards())) > 1]


def preflight():
    dataset = Dataset()
    icons = [g.record for i in range(len(dataset)) for g in dataset.get_batch(i)]
    count = CFG["model"]["rl_group_size"]
    inputs = sum(prompt(r, 256).length * count for r in icons)
    outputs = len(icons) * count * CFG["model"]["max_output_tokens"]
    evaluation = evaluation_usage(read_record(ROOT / "data/test.md"))
    usage = {
        "prefill": inputs + evaluation["prefill"],
        "sample": outputs + evaluation["sample"],
        "train": inputs + outputs,
    }
    result = {
        "at": now(),
        "steps": len(dataset),
        "groups": len(icons),
        "rollout_outputs": len(icons) * count,
        "reservation_usage": usage,
        "maximum_total_usd": float(cost(usage)),
        "protected_evaluation_usd": float(cost(evaluation)),
        "mode": "synchronous cookbook importance_sampling GRPO, no KL forward passes",
    }
    write_record(
        ROOT / "evidence/rl-preflight.md",
        result,
        "Price every rollout, update input, and the complete locked evaluation.",
    )
    return result


def run():
    verify_lock()
    if not (ROOT / "evidence/sft-summary.md").exists():
        raise StopGate("complete SFT evaluation required before RL")
    if any(r["phase"] == "phase3" for r in entries()):
        raise StopGate("RL already attempted; inspect before repeating any paid update")
    checkpoint_size_basis()
    # Establish sampler storage and protect it through final state saving before paid work.
    bound = sampler_size_bound()
    priced = preflight()
    check_capacity("phase3", priced["reservation_usage"])
    storage_guard("phase3", extra_bytes=2 * bound)
    state = read_record(ROOT / "evidence/phase2-checkpoint.md")["state_path"]
    config = train.Config(
        learning_rate=CFG["model"]["rl_learning_rate"],
        dataset_builder=Builder(),
        model_name=MODEL,
        recipe_name="pixel_miser_image_grpo",
        max_tokens=4096,
        log_path=str(ROOT / "runs/rl"),
        renderer_name="tml_v0",
        load_checkpoint_path=state,
        lora_rank=8,
        max_steps=8,
        temperature=0.8,
        eval_every=0,
        save_every=0,
        rollout_error_tolerance=False,
        remove_constant_reward_groups=True,
        termination=TerminationRewardPolicy(zero_reward_on_limit=False),
        compute_post_kl=False,
        num_groups_to_log=0,
        session_name="pixel-miser-grpo",
    )
    original = tinker.ServiceClient
    factory = lambda *a, **kw: RLService(
        original, "phase3", priced["protected_evaluation_usd"], *a, **kw
    )
    try:
        with (
            patch.object(tinker, "ServiceClient", factory),
            patch.object(
                checkpoint_utils, "CheckpointManager", manager_class("phase3", temporary_bytes=bound)
            ),
            patch.object(train, "remove_constant_reward_groups", audit_groups),
        ):
            asyncio.run(train.main(config))
    except StopGate as error:
        write_record(
            ROOT / "evidence/rl-stop.md",
            {"at": now(), "reason": str(error), "trained_evaluation": None},
            "Record an RL gate without inventing a trained result.",
        )
        decision(
            "phase3",
            "Stopped RL at retained gate",
            str(error),
            "evidence/rl-stop.md",
            "stopped",
        )
        raise
    decision(
        "phase3",
        "Completed cookbook image GRPO",
        "Reward faithful answers with fewer tokens and commands",
        "evidence/phase3-checkpoint.md",
        "evaluation next",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["preflight", "run"])
    print(preflight() if parser.parse_args().command == "preflight" else run())

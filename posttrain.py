# Purpose: choose image GRPO or the authorized storage fallback and run reward-selected SFT.
# Scope: generated training icons, one rejection-sampling round, and cookbook training only.
import argparse
import asyncio
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from unittest.mock import patch

import numpy as np
import tinker
from tinker_cookbook import checkpoint_utils
from tinker_cookbook.supervised import train

from access import MODEL, api_key
from artifacts import ROOT, decision, now, read_record, write_record
from baseline import evaluation_usage, sample_with_retry
from budget import CFG, StopGate, check_capacity, cost
from pilot import new_sampler
from prompting import prompt
from reward import training_reward
from sft import Builder, Service, datum, manager_class, storage_guard
from storage import inspect_storage


def choose_mode():
    checkpoint = read_record(ROOT / "evidence/phase2-checkpoint.md")
    current = inspect_storage()
    bound = checkpoint.get("sampler_upper_bound_bytes")
    exported = (
        read_record(ROOT / "evidence/sft-sampler.md")
        if (ROOT / "evidence/sft-sampler.md").exists()
        else {}
    )
    measured_sampler = (exported.get("checkpoint") or {}).get("size_bytes")
    removable = measured_sampler if exported.get("status") == "saved" else 0
    # Plan one final state plus overlap of old/new ephemeral weights. The full
    # measured state is the user-approved conservative sampler-size basis.
    projected = (
        current.get("current_bytes", 0)
        - removable
        + int(np.ceil(1.01 * bound + 2.02 * (measured_sampler or bound)))
        if bound
        else None
    )
    mode = (
        "GRPO"
        if bound and current["status"] == "ok" and projected <= 80_000_000_000
        else "RS-SFT"
    )
    result = {
        "at": now(),
        "mode": mode,
        "RL_API_used": mode == "GRPO",
        "measured_state_bytes": bound,
        "measured_sampler_bytes": measured_sampler,
        "conservative_sampler_upper_bytes": measured_sampler or bound,
        "removable_SFT_sampler_bytes": removable,
        "projection_basis": "after removing our reproducible SFT export: final state plus overlap of two temporary sampler exports, with one percent metadata headroom",
        "current_account_bytes": current.get("current_bytes"),
        "projected_GRPO_bytes": projected if bound else None,
        "storage_threshold_bytes": 80_000_000_000,
        "reason": "Measured sizes with conservative temporary overlap exceed the storage gate, or size is unknown"
        if mode == "RS-SFT"
        else "Measured bound and account headroom permit GRPO",
    }
    write_record(
        ROOT / "evidence/phase3-mode.md",
        result,
        "Choose the authorized storage fallback before any Phase 3 paid request.",
    )
    return result


def rs_records():
    used = {r["id"] for r in read_record(ROOT / "data/sft.md")}
    pool = [r for r in read_record(ROOT / "data/train.md") if r["id"] not in used]
    order = np.random.default_rng(1729).permutation(len(pool))[:128]
    return [pool[i] for i in order]


def preflight():
    records = rs_records()
    maximum = max(prompt(r, 256).length for r in records)
    training_positions = len(records) * (maximum + 4096 + 32)
    evaluation = evaluation_usage(read_record(ROOT / "data/test.md"))
    protection = float(cost({"train": training_positions, **evaluation}))
    usage = {
        "prefill": sum(prompt(r, 256).length * 4 for r in records)
        + evaluation["prefill"],
        "sample": len(records) * 4 * 4096 + evaluation["sample"],
        "train": training_positions,
    }
    result = {
        "at": now(),
        "mode": "RS-SFT",
        "rounds": 1,
        "groups": len(records),
        "group_size": 4,
        "maximum_rollout_responses": len(records) * 4,
        "maximum_train_positions": training_positions,
        "reservation_usage": usage,
        "maximum_total_usd": float(cost(usage)),
        "protected_training_and_evaluation_usd": protection,
        "protected_evaluation_usd": float(cost(evaluation)),
        "source": "seeded unused generator training instances, no test/development icons",
    }
    write_record(
        ROOT / "evidence/rs-preflight.md",
        result,
        "Price one reward-selected sampling round, its training bound, and the locked evaluation.",
    )
    return records, result


def grade_round(records, outputs, collected_at=None):
    calibration = read_record(ROOT / "evidence/calibration.md")
    lookup = {r["id"]: r for r in records}
    selected, group_log = [], []
    for output in outputs:
        icon = lookup[output["icon_id"]]
        samples = output["samples"]
        rewards = [
            training_reward(
                s,
                s["output_tokens"],
                s["parse_ok"] and s["stop_reason"] != "length",
                calibration[icon["family"]],
            )
            for s in samples
        ]
        qualifying = [
            i
            for i, s in enumerate(samples)
            if s["faithful"] and s["parse_ok"] and s["stop_reason"] != "length"
        ]
        winner = (
            max(
                qualifying,
                key=lambda i: (
                    rewards[i],
                    samples[i]["F"],
                    -samples[i]["output_tokens"],
                    -samples[i]["L"],
                    -i,
                ),
            )
            if qualifying
            else None
        )
        if winner is not None:
            block = (
                re.search(
                    r"(?ms)^\s*```(?:pixel)?\s*\n.*?^\s*```\s*$",
                    samples[winner]["text"],
                )
                .group()
                .strip()
            )
            selected.append(
                {
                    **icon,
                    "sft_target": block,
                    "source_request": output["request_id"],
                    "source_sample_index": winner,
                }
            )
        group_log.append(
            {
                "icon_id": icon["id"],
                "rewards": rewards,
                "zero_variance": len(set(rewards)) == 1,
                "selected_index": winner,
                "mean_F": float(np.mean([s["F"] for s in samples])),
                "parse_rate": float(np.mean([s["parse_ok"] for s in samples])),
                "mean_output_tokens": float(
                    np.mean([s["output_tokens"] for s in samples])
                )
                if all(s["output_tokens"] is not None for s in samples)
                else None,
                "mean_commands_parseable": float(
                    np.mean([s["L"] for s in samples if s["L"] is not None])
                )
                if any(s["L"] is not None for s in samples)
                else None,
            }
        )
    variance = float(np.mean([g["zero_variance"] for g in group_log]))
    selected_tokens = sum(datum(r).model_input.length for r in selected)
    all_samples = [s for output in outputs for s in output["samples"]]
    lengths = [s["L"] for s in all_samples if s["L"] is not None]
    summary = {
        "at": collected_at or now(),
        "round": 1,
        "groups": len(group_log),
        "zero_variance_share": variance,
        "mean_reward": float(np.mean([v for g in group_log for v in g["rewards"]])),
        "mean_F": float(np.mean([g["mean_F"] for g in group_log])),
        "parse_rate": float(np.mean([g["parse_rate"] for g in group_log])),
        "finish_rate": float(
            np.mean(
                [
                    s["parse_ok"]
                    and s["stop_reason"] not in ("length", "request_failure")
                    for s in all_samples
                ]
            )
        ),
        "mean_commands_parseable": float(np.mean(lengths)) if lengths else None,
        "mean_output_tokens": float(np.mean([s["output_tokens"] for s in all_samples]))
        if all(s["output_tokens"] is not None for s in all_samples)
        else None,
        "faithful_candidate_group_share": len(selected) / len(records),
        "selected_family_counts": {
            f: sum(r["family"] == f for r in selected)
            for f in CFG["data"]["train_families"]
        },
        "selected_examples": len(selected),
        "selected_train_positions": selected_tokens,
        "group_details": group_log,
    }
    write_record(
        ROOT / "evidence/rs-round.md",
        summary,
        "Log all group variation before rejection filtering or SFT.",
    )
    write_record(
        ROOT / "data/rs.md",
        selected,
        "Keep only faithful model blocks paired with their original generated target images.",
    )
    return selected, summary


def run_rs():
    if (ROOT / "evidence/rl-stop.md").exists():
        raise StopGate(
            "Phase 3 already stopped; a new approved amendment is required before more paid work"
        )
    if not (ROOT / "evidence/sft-summary.md").exists():
        raise StopGate("complete locked SFT evaluation before Phase 3")
    if (ROOT / "evidence/phase3-checkpoint.md").exists():
        return True
    records, priced = preflight()
    check_capacity("phase3", priced["reservation_usage"])
    storage_guard("phase3")
    state = read_record(ROOT / "evidence/phase2-checkpoint.md")["state_path"]
    sampling_path = read_record(ROOT / "evidence/sft-sampler.md")["sampler_path"]
    client = new_sampler(tinker.ServiceClient(api_key=api_key()), sampling_path)
    path = ROOT / "evidence/rs-rollouts.md"
    outputs = read_record(path) if path.exists() else []
    done = {r["icon_id"] for r in outputs}
    first_error = None
    with ThreadPoolExecutor(max_workers=8) as executor:
        futures = [
            executor.submit(
                sample_with_retry,
                client,
                r,
                256,
                "phase3",
                temperature=0.8,
                count=4,
                run_id="rs-round1-v1",
                model_identity=sampling_path,
                protected_usd=priced["protected_training_and_evaluation_usd"],
            )
            for r in records
            if r["id"] not in done
        ]
        for future in as_completed(futures):
            if future.cancelled():
                continue
            try:
                outputs.append(future.result())
                outputs.sort(key=lambda r: r["icon_id"])
                write_record(
                    path,
                    outputs,
                    "Retain all reward-selection candidates and attempt receipts.",
                )
                print(f"RS-SFT: {len(outputs)}/{len(records)} groups saved", flush=True)
            except Exception as error:  # noqa: BLE001 — drain admitted calls before propagating.
                first_error = first_error or error
                for pending in futures:
                    pending.cancel()
    if first_error:
        raise first_error
    selected, summary = grade_round(records, outputs)
    variance = summary["zero_variance_share"]
    selected_tokens = summary["selected_train_positions"]
    if variance > CFG["analysis"]["zero_variance_stop_share_above"] or not selected:
        write_record(
            ROOT / "evidence/rl-stop.md",
            {
                "at": now(),
                "reason": "RS-SFT reward groups have majority zero variance or no faithful candidate",
                "zero_variance_share": variance,
            },
            "Preserve the authorized group-variance stop and retain SFT as the final evaluated model.",
        )
        return False
    check_capacity(
        "phase3",
        {
            "train": selected_tokens,
            **evaluation_usage(read_record(ROOT / "data/test.md")),
        },
    )
    config = train.Config(
        log_path=str(ROOT / "runs/rs"),
        model_name=MODEL,
        recipe_name="pixel_miser_rs_sft",
        renderer_name="tml_v0",
        dataset_builder=Builder(data_path=str(ROOT / "data/rs.md")),
        load_checkpoint_path=state,
        learning_rate=CFG["model"]["sft_learning_rate"],
        lora_rank=8,
        num_epochs=1,
        submit_ahead=0,
        save_every=0,
        eval_every=0,
        infrequent_eval_every=0,
        session_name="pixel-miser-rs-sft",
    )
    original = tinker.ServiceClient
    factory = lambda *a, **kw: Service(
        original, "phase3", priced["protected_evaluation_usd"], *a, **kw
    )
    with (
        patch.object(tinker, "ServiceClient", factory),
        patch.object(
            checkpoint_utils,
            "CheckpointManager",
            manager_class("phase3", export_sampler=True),
        ),
    ):
        asyncio.run(train.main(config))
    decision(
        "phase3",
        "Completed one reward-selected SFT round",
        "Authorized storage fallback preserves the reward gate without ephemeral exports",
        "evidence/rs-round.md; evidence/phase3-checkpoint.md",
        "RS-SFT; full evaluation next",
    )
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["choose", "preflight", "report", "run"])
    command = parser.parse_args().command
    if command == "choose":
        print(choose_mode())
    elif command == "preflight":
        print(preflight()[1])
    elif command == "report":
        prior = read_record(ROOT / "evidence/rs-round.md")
        _, summary = grade_round(
            rs_records(), read_record(ROOT / "evidence/rs-rollouts.md"), prior["at"]
        )
        print({k: v for k, v in summary.items() if k != "group_details"})
    elif choose_mode()["mode"] == "RS-SFT":
        run_rs()
    else:
        from rl import run

        run()

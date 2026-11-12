# Purpose: fine-tune direct pixel answers through the cookbook image SFT trainer.
# Scope: token-priced data selection, guarded SDK calls, and one final state checkpoint.
import argparse
import asyncio
import math
from contextlib import contextmanager
from unittest.mock import patch

import chz
import numpy as np
import tinker
from tinker_cookbook import checkpoint_utils
from tinker_cookbook.renderers import TrainOnWhat
from tinker_cookbook.supervised import train
from tinker_cookbook.supervised.common import datum_from_model_input_weights
from tinker_cookbook.supervised.types import SupervisedDataset, SupervisedDatasetBuilder

from access import MODEL, api_key
from artifacts import ROOT, decision, now, read_record, write_record
from baseline import evaluation_usage, no_room_gate
from budget import (
    CFG,
    StopGate,
    block_new_spend,
    check_capacity,
    cost,
    entries,
    reconcile,
    reserve,
)
from pilot import send_once, verify_lock
from prompting import messages, renderer
from request_policy import Attempt, install, own_future
from storage import checkpoint_size_basis, inspect_storage


def datum(record):
    conversation = messages(record, 256) + [
        {"role": "assistant", "content": record.get("sft_target", record["reference"])}
    ]
    model_input, weights = renderer().build_supervised_example(
        conversation, train_on_what=TrainOnWhat.LAST_ASSISTANT_MESSAGE, effort=0.0
    )
    result = datum_from_model_input_weights(model_input, weights)
    assert sum(result.loss_fn_inputs["weights"].data) > 0
    assert len([c for c in result.model_input.chunks if c.type == "image"]) == 2
    return result


def preflight():
    verify_lock()
    pool = read_record(ROOT / "data/train.md")
    evaluation = float(cost(evaluation_usage(read_record(ROOT / "data/test.md"))))
    available = CFG["budget"]["phase2_usd"] - evaluation
    selected, tokens = [], 0
    # Generator order cycles through all six families; price complete cycles only.
    for offset in range(0, len(pool) - 5, 6):
        group = pool[offset : offset + 6]
        group_tokens = sum(datum(r).model_input.length for r in group)
        if float(cost({"train": tokens + group_tokens})) > available:
            break
        selected.extend(group)
        tokens += group_tokens
    assert selected
    write_record(
        ROOT / "data/sft.md",
        selected,
        "Keep the balanced training subset chosen by token price alone.",
    )
    result = {
        "at": now(),
        "pool_examples": len(pool),
        "selected_examples": len(selected),
        "family_counts": {
            f: sum(r["family"] == f for r in selected)
            for f in CFG["data"]["train_families"]
        },
        "input_positions": tokens,
        "training_maximum_usd": float(cost({"train": tokens})),
        "protected_evaluation_usd": evaluation,
        "total_maximum_usd": float(cost({"train": tokens})) + evaluation,
        "batch_size": CFG["model"]["train_batch_size"],
        "batches": math.ceil(len(selected) / CFG["model"]["train_batch_size"]),
        "rank": CFG["model"]["lora_rank"],
        "learning_rate": CFG["model"]["sft_learning_rate"],
        "target": "reference fenced pixel block only, final assistant message and stop boundary",
    }
    write_record(
        ROOT / "evidence/sft-preflight.md",
        result,
        "Price all image SFT input positions and protect the complete evaluation.",
    )
    return result


class Dataset(SupervisedDataset):
    def __init__(self, records):
        self.data = [datum(r) for r in records]
        self.order = np.arange(len(self.data))

    def set_epoch(self, seed=0):
        self.order = np.random.default_rng(seed + 1729).permutation(len(self.data))

    def get_batch(self, index):
        size = CFG["model"]["train_batch_size"]
        return [self.data[i] for i in self.order[index * size : (index + 1) * size]]

    def __len__(self):
        return math.ceil(len(self.data) / CFG["model"]["train_batch_size"])


@chz.chz
class Builder(SupervisedDatasetBuilder):
    data_path: str = str(ROOT / "data/sft.md")

    def __call__(self):
        return Dataset(read_record(self.data_path)), None


def storage_guard(phase, extra_bytes=0, new_bytes=None):
    current = inspect_storage()
    if current["status"] != "ok":
        raise StopGate("live checkpoint sizes are unresolved")
    basis = checkpoint_size_basis()
    comparable = [
        r["size_bytes"]
        for r in basis["existing_checkpoints"]
        if r["base_model"] == MODEL
        and r["lora_rank"] == CFG["model"]["lora_rank"]
        and r["checkpoint_type"] == "training"
    ]
    if not comparable:
        raise StopGate("no comparable checkpoint size for storage reservation")
    upper = math.ceil(max(comparable) * 1.01) if new_bytes is None else int(new_bytes)
    projected = current["current_bytes"] + upper + extra_bytes
    result = {
        "at": now(),
        "phase": phase,
        "current_bytes": current["current_bytes"],
        "reserved_checkpoint_bytes": upper,
        "additional_reserved_bytes": extra_bytes,
        "projected_bytes": projected,
        "current_checkpoints": max(
            current["aggregate_checkpoint_count"], current["inventory_checkpoint_count"]
        ),
        "notify_bytes": 80_000_000_000,
        "size_basis_margin": 0.01,
    }
    write_record(
        ROOT / f"evidence/{phase}-storage-preflight.md",
        result,
        "Check live account storage before creating a persistent checkpoint.",
    )
    if projected > 80_000_000_000 or result["current_checkpoints"] + 1 > 100:
        raise StopGate(
            "storage would pass the user's notification threshold; user review required"
        )
    return result


class MeasuredFuture:
    def __init__(self, future, context, count, phase):
        self.future, self.request, self.count, self.phase = (
            future,
            context,
            count,
            phase,
        )

    def __await__(self):
        return self.resolve().__await__()

    async def resolve(self):
        try:
            result = await self.future
        except Exception:
            block_new_spend()
            raise
        request = self.request.request
        path = ROOT / f"evidence/training/{request}.md"
        write_record(
            path,
            {
                "request_id": request,
                "at": now(),
                "train_input_positions": self.count,
                "metrics": result.metrics,
                "output_sequences": len(getattr(result, "loss_fn_outputs", [])),
                "usage_basis": "SDK datum.model_input.length for every submitted input position, as in cookbook CostTracker",
            },
            "Retain training input usage and returned SDK metrics.",
        )
        reconcile(request, {"train": self.count}, str(path.relative_to(ROOT)))
        return result


class GuardTraining:
    def __init__(self, client, phase, protection):
        self.client, self.phase, self.protection = client, phase, protection
        disable_retries(client.holder)
        install(client.holder)
        self.current = None
        original = client.holder.aclient

        @contextmanager
        def guarded_connection(pool_type):
            with original(pool_type) as http:
                yield (
                    TrainingHTTP(http, self)
                    if str(pool_type.value) == "train"
                    else http
                )

        client.holder.aclient = guarded_connection

    def __getattr__(self, name):
        return getattr(self.client, name)

    def forward_backward(self, data, *args, **kwargs):
        count = sum(d.model_input.length for d in data)
        request = reserve(
            self.phase, "cookbook forward_backward", {"train": count}, self.protection
        )
        context = self.current = Attempt(
            request,
            self.phase,
            "cookbook forward_backward",
            {"train": count},
            self.protection,
            metadata={"operation": "forward_backward"},
        )
        try:
            future = self.client.forward_backward(data, *args, **kwargs)
        except Exception:
            block_new_spend()
            raise
        return MeasuredFuture(future, context, count, self.phase)

    def optim_step(self, *args, **kwargs):
        request = reserve(self.phase, "cookbook optim_step", {}, self.protection)
        self.optimizer = Attempt(
            request,
            self.phase,
            "cookbook optim_step",
            {},
            self.protection,
            metadata={"operation": "optim_step"},
        )
        return MeasuredFuture(
            self.client.optim_step(*args, **kwargs), self.optimizer, 0, self.phase
        )


class TrainingHTTP:
    """Meter explicit retries of a submission using its original wire sequence."""

    def __init__(self, client, guard):
        self.client, self.guard = client, guard

    def __getattr__(self, name):
        return getattr(self.client, name)

    @property
    def training(self):
        return TrainingResource(self.client.training, self.guard)


class TrainingResource:
    def __init__(self, resource, guard):
        self.resource, self.guard = resource, guard

    def __getattr__(self, name):
        return getattr(self.resource, name)

    async def forward_backward(self, *args, **kwargs):
        context = self.guard.current
        for attempt in range(2):
            try:
                result = await self.resource.forward_backward(*args, **kwargs)
            except (tinker.APIError, TimeoutError, ConnectionError) as error:
                context.failed(error)
            else:
                own_future(self.guard.client.holder, result, context)
                return result

    async def optim_step(self, *args, **kwargs):
        context = self.guard.optimizer
        for attempt in range(2):
            try:
                result = await self.resource.optim_step(*args, **kwargs)
            except (tinker.APIError, TimeoutError, ConnectionError) as error:
                context.failed(error)
            else:
                own_future(self.guard.client.holder, result, context)
                return result


class Service:
    def __init__(self, original, phase, protection, *args, **kwargs):
        self.client = original(*args, **kwargs, api_key=api_key())
        self.phase, self.protection = phase, protection
        disable_retries(self.client.holder)

    def __enter__(self):
        self.client.__enter__()
        return self

    def __exit__(self, *args):
        return self.client.__exit__(*args)

    def __getattr__(self, name):
        return getattr(self.client, name)

    async def create_lora_training_client(self, *args, **kwargs):
        return GuardTraining(
            await self.client.create_lora_training_client(*args, **kwargs),
            self.phase,
            self.protection,
        )

    async def create_training_client_from_state(self, *args, **kwargs):
        return GuardTraining(
            await self.client.create_training_client_from_state(*args, **kwargs),
            self.phase,
            self.protection,
        )


def disable_retries(holder):
    """Disable both retry layers on existing and future pinned-SDK clients."""
    holder.execute_with_retries = send_once
    holder._constructor_kwargs["max_retries"] = 0
    pools = list(holder._client_pools.values())
    if holder._auth_pool is not None:
        pools.append(holder._auth_pool)
    for pool in pools:
        pool._constructor_kwargs["max_retries"] = 0
        for client in pool._clients:
            client.max_retries = 0


def manager_class(phase, temporary_bytes=0, export_sampler=False):
    original = checkpoint_utils.CheckpointManager

    class Manager(original):
        async def save_final_async(self, loop_state):
            kind = "state"
            if export_sampler:
                from checkpoints import remove_sampler

                measured = read_record(ROOT / "evidence/sft-sampler.md")["checkpoint"][
                    "size_bytes"
                ]
                remove_sampler("sft")
                try:
                    storage_guard(phase, extra_bytes=math.ceil(measured * 1.01))
                except StopGate:
                    storage_guard(phase)
                else:
                    kind = "both"
            else:
                storage_guard(phase, extra_bytes=temporary_bytes)
            paths = await checkpoint_utils.save_checkpoint_async(
                training_client=self._training_client,
                name="final",
                log_path=self._log_path,
                kind=kind,
                loop_state=loop_state,
                ttl_seconds=None,
                store=self._store,
            )
            after = inspect_storage()
            checkpoint = next(
                (
                    r
                    for r in after.get("inventory", [])
                    if r["path"] == paths["state_path"]
                ),
                None,
            )
            write_record(
                ROOT / f"evidence/{phase}-checkpoint.md",
                {
                    "at": now(),
                    **paths,
                    "checkpoint": checkpoint,
                    "account_current_bytes": after.get("current_bytes"),
                    "best_equals_final": True,
                    "sampler_upper_bound_bytes": checkpoint["size_bytes"]
                    if checkpoint
                    else None,
                    "sampler_bound_basis": "User-approved full training state size; conservative bound for its weights-only sampler export",
                },
                "Keep one final training state and its observed storage size.",
            )
            if not checkpoint or checkpoint["size_bytes"] is None:
                raise StopGate("new checkpoint size remains unknown")
            sampler_checkpoint = next(
                (
                    r
                    for r in after.get("inventory", [])
                    if r["path"] == paths.get("sampler_path")
                ),
                None,
            )
            if sampler_checkpoint:
                write_record(
                    ROOT / "evidence/final-sampler.md",
                    {
                        "at": now(),
                        "status": "saved",
                        "sampler_path": paths["sampler_path"],
                        "source_state_path": paths["state_path"],
                        "checkpoint": sampler_checkpoint,
                        "account_current_bytes": after.get("current_bytes"),
                        "owned_by_pixel_miser": True,
                    },
                    "Retain the final sampler exported from the live training client within the storage gate.",
                )
            await self.finalize_async()
            return paths

    return Manager


def run():
    verify_lock()
    if not (ROOT / "evidence/base-summary.md").exists():
        raise StopGate("complete baseline required before SFT")
    no_room_gate()
    if any(r["phase"] == "phase2" for r in entries()):
        raise StopGate(
            "SFT already attempted; inspect receipts rather than silently train twice"
        )
    priced = preflight()
    check_capacity(
        "phase2",
        {
            "train": priced["input_positions"],
            **evaluation_usage(read_record(ROOT / "data/test.md")),
        },
    )
    storage_guard("phase2")
    config = train.Config(
        log_path=str(ROOT / "runs/sft"),
        model_name=MODEL,
        recipe_name="pixel_miser_image_sft",
        renderer_name="tml_v0",
        dataset_builder=Builder(),
        learning_rate=CFG["model"]["sft_learning_rate"],
        lora_rank=CFG["model"]["lora_rank"],
        num_epochs=1,
        save_every=0,
        eval_every=0,
        infrequent_eval_every=0,
        submit_ahead=0,
        session_name="pixel-miser-sft",
    )
    original = tinker.ServiceClient
    factory = lambda *a, **kw: Service(
        original, "phase2", priced["protected_evaluation_usd"], *a, **kw
    )
    with (
        patch.object(tinker, "ServiceClient", factory),
        patch.object(checkpoint_utils, "CheckpointManager", manager_class("phase2")),
    ):
        asyncio.run(train.main(config))
    decision(
        "phase2",
        "Trained block-only image SFT using cookbook",
        "Test whether direct answers preserve fidelity",
        "evidence/phase2-checkpoint.md",
        "trained; evaluation next",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["preflight", "run"])
    print(preflight() if parser.parse_args().command == "preflight" else run())

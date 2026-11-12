# Purpose: export service-compatible sampler checkpoints and clean up only our reproducible exports.
# Scope: measured storage bounds, preserved training states, and zero-token control receipts.
import argparse
import math

import tinker

from access import api_key
from artifacts import ROOT, decision, now, read_record, write_record
from budget import StopGate, reconcile, reserve
from failure_policy import retain_failure
from sft import disable_retries, storage_guard
from storage import inspect_storage


def sampler(label, phase, state_path):
    path = ROOT / f"evidence/{label}-sampler.md"
    if path.exists():
        saved = read_record(path)
        if saved.get("status") == "saved":
            return saved
    observed = [
        read_record(p)["checkpoint"]["size_bytes"]
        for p in (ROOT / "evidence").glob("*-sampler.md")
        if read_record(p).get("checkpoint", {}).get("size_bytes")
    ]
    state = read_record(
        ROOT
        / (
            "evidence/phase2-checkpoint.md"
            if label == "sft"
            else "evidence/phase3-checkpoint.md"
        )
    )
    upper = math.ceil(
        (max(observed) if observed else state["checkpoint"]["size_bytes"]) * 1.01
    )
    parent = None
    for attempt in range(2):
        storage_guard(phase + "-sampler", new_bytes=upper)
        request = reserve(phase, f"export {label} sampler", {}, retry_of=parent)
        try:
            with tinker.ServiceClient(
                api_key=api_key(), display_name=f"pixel-miser-{label}-export"
            ) as service:
                disable_retries(service.holder)
                client = service.create_training_client_from_state(state_path).result()
                result = client.save_weights_for_sampler("evaluation").result()
        except (
            tinker.APIError,
            RuntimeError,
            TimeoutError,
            ConnectionError,
            ValueError,
        ) as error:
            retain_failure(
                request,
                phase,
                error,
                {"operation": "sampler export", "state_path": state_path},
            )
            parent = request
            if attempt:
                raise
        else:
            after = inspect_storage()
            checkpoint = next(
                (r for r in after.get("inventory", []) if r["path"] == result.path),
                None,
            )
            saved = {
                "at": now(),
                "status": "saved",
                "sampler_path": result.path,
                "source_state_path": state_path,
                "checkpoint": checkpoint,
                "reserved_upper_bytes": upper,
                "account_current_bytes": after.get("current_bytes"),
                "owned_by_pixel_miser": True,
            }
            write_record(
                path,
                saved,
                "Retain the actual sampler checkpoint size and its preserved source state.",
            )
            reconcile(request, {}, str(path.relative_to(ROOT)))
            if checkpoint is None or checkpoint["size_bytes"] is None:
                raise StopGate(
                    "sampler exported but actual size is not yet exposed; inspect storage before another save"
                )
            decision(
                phase,
                f"Exported {label} sampler and measured its size",
                "The service rejects training-state paths for sampling",
                str(path.relative_to(ROOT)),
                "sampler ready; source state retained",
            )
            return saved


def remove_sampler(label):
    path = ROOT / f"evidence/{label}-sampler.md"
    saved = read_record(path)
    if saved["status"] == "deleted":
        return
    if not saved.get("owned_by_pixel_miser") or not saved.get("source_state_path"):
        raise StopGate(
            "refuse to delete any checkpoint without our ownership and preserved-state receipt"
        )
    tinker.RestClient(api_key=api_key()).delete_checkpoint_from_tinker_path(
        saved["sampler_path"]
    ).result()
    saved.update(
        status="deleted",
        deleted_at=now(),
        deletion_reason="reproducible sampler export; preserved source state remains",
    )
    write_record(
        path,
        saved,
        "Keep the measured sampler receipt after cleaning up our reproducible export.",
    )
    inspect_storage()
    decision(
        "storage",
        f"Removed our {label} sampler export",
        "Preserved state can recreate it; release storage for the next final save",
        str(path.relative_to(ROOT)),
        "only our temporary export deleted",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["export-sft", "export-final", "remove-sft"])
    command = parser.parse_args().command
    if command == "remove-sft":
        remove_sampler("sft")
    else:
        label, phase = (
            ("sft", "phase2") if command == "export-sft" else ("final", "phase3")
        )
        state = read_record(ROOT / f"evidence/{phase}-checkpoint.md")["state_path"]
        print(sampler(label, phase, state))

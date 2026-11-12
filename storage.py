# Purpose: inspect account storage and checkpoint sizes before any save is attempted.
# Scope: read-only, account-wide totals plus paginated inventory; no checkpoint deletion.
import argparse

import tinker

from access import api_key
from artifacts import ROOT, now, read_record, write_record
from budget import StopGate


def inspect_storage():
    record = {"checked_at": now(), "status": "unknown"}
    try:
        key = api_key()
        aggregate = (
            tinker.AdminClient(api_key=key)
            .get_current_checkpoint_storage_usage()
            .result(timeout=45)
        )
        client = tinker.RestClient(api_key=key)
        inventory, offset = [], 0
        while True:
            response = client.list_user_checkpoints(limit=100, offset=offset).result(
                timeout=45
            )
            inventory.extend(
                {
                    "path": c.tinker_path,
                    "size_bytes": c.size_bytes,
                    "type": c.checkpoint_type,
                    "base_model": c.base_model,
                }
                for c in response.checkpoints
            )
            offset += len(response.checkpoints)
            if not response.cursor or offset >= response.cursor.total_count:
                break
            if not response.checkpoints:
                raise StopGate("incomplete checkpoint pagination")
        sizes_known = all(c["size_bytes"] is not None for c in inventory)
        aggregate_bytes = sum(r.size_bytes for r in aggregate.data)
        inventory_bytes = sum(c["size_bytes"] or 0 for c in inventory)
        record.update(
            status="ok" if sizes_known else "missing_checkpoint_sizes",
            aggregate_bytes=aggregate_bytes,
            inventory_bytes=inventory_bytes,
            current_bytes=max(aggregate_bytes, inventory_bytes),
            aggregate_checkpoint_count=sum(r.checkpoint_count for r in aggregate.data),
            inventory=inventory,
            inventory_checkpoint_count=len(inventory),
            aggregate_may_lag=True,
        )
    except (RuntimeError, tinker.APIError, TimeoutError, ValueError) as error:
        record["error_type"] = type(error).__name__
    write_record(
        ROOT / "evidence/storage.md",
        record,
        "Record live account storage and checkpoint sizes.",
    )
    history_path = ROOT / "evidence/storage-history.md"
    history = read_record(history_path) if history_path.exists() else []
    history.append({k: record.get(k) for k in ("checked_at", "status", "current_bytes", "aggregate_checkpoint_count", "inventory_checkpoint_count")})
    write_record(history_path, history, "Retain dated account-storage observations without overwriting their numeric provenance.")
    return record


def checkpoint_size_basis():
    client = tinker.RestClient(api_key=api_key())
    rows = []
    for checkpoint in read_record(ROOT / "evidence/storage.md")["inventory"]:
        run = client.get_training_run(checkpoint["path"].split("/")[2]).result(
            timeout=45
        )
        rows.append(
            {
                "base_model": run.base_model,
                "lora_rank": run.lora_rank,
                "checkpoint_type": checkpoint["type"],
                "size_bytes": checkpoint["size_bytes"],
            }
        )
    result = {
        "at": now(),
        "existing_checkpoints": rows,
        "scope": "Read-only size basis for future planning; no checkpoint created.",
    }
    write_record(
        ROOT / "evidence/checkpoint-size-basis.md",
        result,
        "Record observed checkpoint sizes and adapter ranks before planning a save.",
    )
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "command", choices=["usage", "basis"], nargs="?", default="usage"
    )
    result = (
        checkpoint_size_basis()
        if parser.parse_args().command == "basis"
        else inspect_storage()
    )
    print({k: v for k, v in result.items() if k != "inventory"})

# Purpose: regenerate all frozen generator manifests without replacing the experiment data.
# Scope: offline seeds, leakage exclusions, and exact structural comparisons.
import hashlib
import json

from artifacts import ROOT, now, read_record, write_record
from budget import CFG
from gen import HELDOUT_FAMILIES, TRAIN_FAMILIES, generate


def digest(records):
    return hashlib.sha256(
        json.dumps(records, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def main():
    dev = generate(
        CFG["data"]["development_icons"], TRAIN_FAMILIES, "development", 1729000
    )
    geometries, images = {r["geometry_id"] for r in dev}, {r["image_hash"] for r in dev}
    train = generate(
        CFG["data"]["candidate_train_icons"],
        TRAIN_FAMILIES,
        "train",
        2729000,
        geometries,
        images,
    )
    test = []
    for stratum, families, count, seed in (
        ("instances", TRAIN_FAMILIES, 36, 3729000),
        ("palettes_positions", TRAIN_FAMILIES, 32, 4729000),
        ("families", HELDOUT_FAMILIES, 32, 5729000),
    ):
        test += generate(count, families, stratum, seed, geometries, images)
    report = {"at": now(), "manifests": {}}
    for name, records in (("development", dev), ("train", train), ("test", test)):
        expected = read_record(ROOT / f"data/{name}.md")
        report["manifests"][name] = {
            "records": len(records),
            "structural_sha256": digest(records),
            "matches_frozen": digest(records) == digest(expected),
        }
    write_record(
        ROOT / "evidence/data-regeneration.md",
        report,
        "Verify exact regeneration from code without overwriting any frozen manifest.",
    )
    assert all(r["matches_frozen"] for r in report["manifests"].values())
    print("All generated manifests exactly match the frozen data.")


if __name__ == "__main__":
    main()

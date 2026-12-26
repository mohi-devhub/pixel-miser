# Purpose: verify the local implementation and save an auditable test result.
# Scope: offline tests and artifact consistency checks only, without model calls.
import hashlib
import unittest

from artifacts import ROOT, now, read_record, write_record
from budget import totals
from gen import geometry_id, target
from reward import score


def main():
    suite = unittest.defaultTestLoader.loadTestsFromNames(
        ["test_core", "test_training"]
    )
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    development = read_record(ROOT / "data/development.md")
    for icon in development:
        assert icon["geometry_id"] == geometry_id(icon["reference"], icon["position"])
    saved_response_count = 0
    locked_counts = {}
    icons = test_ids = None
    if (ROOT / "data/lock.md").exists():
        from pilot import verify_lock

        verify_lock()
        manifests = [
            read_record(ROOT / f"data/{name}.md")
            for name in ("development", "train", "test")
        ]
        assert len({r["geometry_id"] for group in manifests for r in group}) == sum(
            map(len, manifests)
        )
        assert len({r["image_hash"] for group in manifests for r in group}) == sum(
            map(len, manifests)
        )
        icons = {r["id"]: r for group in manifests for r in group}
        test_ids = {r["id"] for r in manifests[-1]}

    progress = {f"{name}-progress.md": name for name in ("base", "sft", "rl")}
    for filename in (*progress, "rs-rollouts.md"):
        path = ROOT / "evidence" / filename
        model = progress.get(filename)
        if not path.exists() or (icons is None and model is None):
            continue
        if model is not None:
            locked_counts[model] = 0
        for record in read_record(path):
            if model is not None:
                if test_ids is None:
                    test_ids = {r["id"] for r in read_record(ROOT / "data/test.md")}
                if record["icon_id"] in test_ids:
                    locked_counts[model] += len(record["samples"])
            if icons is None:
                continue
            icon = icons[record["icon_id"]]
            saved_response_count += len(record["samples"])
            for sample in record["samples"]:
                actual = score(sample["text"], target(icon), icon["L_ref"])
                assert all(sample[key] == value for key, value in actual.items())
                if record["status"] != "failed_terminal":
                    assert sample["output_tokens"] == len(sample["tokens"])
            if record["status"] != "failed_terminal":
                assert record["usage"]["sample"] == sum(
                    s["output_tokens"] for s in record["samples"]
                )
    report = {
        "at": now(),
        "tests_run": result.testsRun,
        "errors": len(result.errors),
        "failures": len(result.failures),
        "saved_scores_recomputed": True,
        "saved_response_count": saved_response_count,
        "locked_observed_test_responses": locked_counts,
        "unresolved_usage_gate_verified": bool(totals()["reserved_usd"]),
        "development_geometry_verified": True,
        "source_sha256": {
            name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
            for name in [
                "dsl.py",
                "gen.py",
                "reward.py",
                "budget.py",
                "pilot.py",
                "test_core.py",
                "prompt.md",
                "prompting.py",
                "experiment.toml",
                "baseline.py",
                "sft.py",
                "rl.py",
                "test_training.py",
                "failure_policy.py",
                "request_policy.py",
                "posttrain.py",
                "export_demo.py",
                "verify_demo.py",
                "sampling_audit.py",
                "results.py",
                "regenerate_data.py",
                "scripts/number_registry.py",
                "demo/index.html",
                "demo/player.js",
                "figures.py",
            ]
        },
    }
    write_record(
        ROOT / "evidence/verification.md",
        report,
        "Preserve local tests and score-recomputation results.",
    )
    if not result.wasSuccessful():
        raise SystemExit(1)


if __name__ == "__main__":
    main()

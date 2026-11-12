# Purpose: audit candidate diversity and prevent repetition of shared-seed multi-sampling.
# Scope: retained token streams only; no new paid calls or causal seed claims.
from artifacts import ROOT, now, read_record, write_record
from budget import StopGate


def guard_group(count, seed):
    if count > 1 and seed is not None:
        raise StopGate(
            "shared-seed multi-sampling duplicated every pilot group; use verified independent candidate streams in an approved amended run"
        )


def main():
    datasets = {}
    for name in ("base-progress", "sft-progress", "rs-rollouts"):
        records = read_record(ROOT / f"evidence/{name}.md")
        groups = [r for r in records if len(r.get("samples", [])) == 4]
        duplicates = sum(
            len({tuple(s["tokens"]) for s in r["samples"]}) == 1 for r in groups
        )
        datasets[name] = {
            "groups": len(groups),
            "all_token_identical_groups": duplicates,
            "identical_share": duplicates / len(groups),
            "all_sequence_ids_distinct": all(
                len({s["sequence_id"] for s in r["samples"]}) == 4 for r in groups
            ),
            "seed_values": sorted({r["seed"] for r in groups}),
            "effective_unique_candidates_per_group": 1
            if duplicates == len(groups)
            else None,
        }
    record = {
        "at": now(),
        "datasets": datasets,
        "deterministic_comparison_affected": False,
        "independent_four_candidate_diagnostics_valid": False,
        "RS_fitted": False,
        "RS_incremental_result": None,
        "interpretation": "All four returns in every group are token-identical. A shared fixed seed is present; its causal role has not been isolated by a varied-seed control. This is a sampling-design limitation, not evidence of model saturation.",
        "SDK_seed_contract": "Random seed for reproducible generation; optional, default None",
        "source": ".venv/lib/python3.12/site-packages/tinker/types/_pydantic_types/sampling_params.py",
        "docs": "https://tinker-docs.thinkingmachines.ai/tinker/api-reference/types/samplingparams/",
        "followup_required": "Before any new paid round, amend the seed strategy, check diversity on development inputs, and reprice independently sampled candidates. The current zero-variance stop remains in force.",
    }
    write_record(
        ROOT / "evidence/sampling-diversity.md",
        record,
        "Record the duplicated stochastic groups and keep causal conclusions appropriately limited.",
    )
    print(record)


if __name__ == "__main__":
    main()

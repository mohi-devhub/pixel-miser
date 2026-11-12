<!-- Purpose: Record the duplicated stochastic groups and keep causal conclusions appropriately limited. -->
<!-- Scope: machine-readable evidence; null means unmeasured. -->
```json
{
  "at": "2026-11-12T22:06:20.632166+00:00",
  "datasets": {
    "base-progress": {
      "groups": 100,
      "all_token_identical_groups": 100,
      "identical_share": 1.0,
      "all_sequence_ids_distinct": true,
      "seed_values": [
        1729
      ],
      "effective_unique_candidates_per_group": 1
    },
    "sft-progress": {
      "groups": 100,
      "all_token_identical_groups": 100,
      "identical_share": 1.0,
      "all_sequence_ids_distinct": true,
      "seed_values": [
        1729
      ],
      "effective_unique_candidates_per_group": 1
    },
    "rs-rollouts": {
      "groups": 128,
      "all_token_identical_groups": 128,
      "identical_share": 1.0,
      "all_sequence_ids_distinct": true,
      "seed_values": [
        1729
      ],
      "effective_unique_candidates_per_group": 1
    }
  },
  "deterministic_comparison_affected": false,
  "independent_four_candidate_diagnostics_valid": false,
  "RS_fitted": false,
  "RS_incremental_result": null,
  "interpretation": "All four returns in every group are token-identical. A shared fixed seed is present; its causal role has not been isolated by a varied-seed control. This is a sampling-design limitation, not evidence of model saturation.",
  "SDK_seed_contract": "Random seed for reproducible generation; optional, default None",
  "source": ".venv/lib/python3.12/site-packages/tinker/types/_pydantic_types/sampling_params.py",
  "docs": "https://tinker-docs.thinkingmachines.ai/tinker/api-reference/types/samplingparams/",
  "followup_required": "Before any new paid round, amend the seed strategy, check diversity on development inputs, and reprice independently sampled candidates. The current zero-variance stop remains in force."
}
```

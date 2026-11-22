<!-- Purpose: summarize project-only usage and conservative pilot cost estimates. -->
<!-- Scope: published rates and saved SDK usage; no account balance or storage inventory. -->
# Pilot cost

Cost estimates use the saved project usage and the experiment.toml rates, plus a 50% margin. Transport and client failures retain their full reservations as conservative charges; their actual usage remains null. These are estimates, not a console billing balance.

## Ledger

| Phase | Estimated raw USD | Estimated USD incl. margin |
| --- | ---: | ---: |
| phase1 | 1.76299932 | 2.67005058 |
| phase2 | 1.25272830 | 1.87909245 |
| phase3 | 0.05357397 | 0.08036095 |
| resolution | 0.07887884 | 0.12764646 |

Total estimated spend including the margin and conservative failure charges: **$4.75715044**. Pending reservations: **$0.00000000**. Source: `evidence/ledger.md`.

## Storage ledger

Checkpoint and sampler sizes are checked before each save. Account inventory and checkpoint addresses are not distributed with this repository.

## Submission follow-up

| Gate | Tinker calls | Additional estimated spend |
| --- | ---: | ---: |
| Gate 1 audit | 0 | $0.00 |
| Gate 2 offline fixes | 0 | $0.00 |

Task spend was **$0.00 of the $3.00 cap**. The learning-rate sweep and optional evaluation were skipped. The ledger above covers the historical pilot.

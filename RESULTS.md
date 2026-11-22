<!-- Purpose: report the pilot's observed outcomes and limits. -->
<!-- Scope: locked generated tests, code scoring, paired bootstrap intervals, and own usage. -->
# Pixel Miser pilot

Inputs were frozen at 256×256 after the exploratory development comparison. The baseline and each completed trained model use the same strong prompt, effort, output cap, icons, and sampling design. Truncation is an endpoint. All metrics include failures unless explicitly conditional.

The SFT direct-answer composite met the prespecified success rule. See estimates below; command compression is secondary.

RS-SFT evaluation is null. Every RS-SFT group had zero reward variance; independent candidate search was invalidated by token-identical returns. No RS fitting occurred.

The candidate-diversity audit invalidated the intended independent four-draw stochastic diagnostics: every multi-sample group returned identical token streams. Calls shared a fixed seed; its causal role was not isolated. Deterministic primary comparisons are unaffected. RS-SFT stopped before fitting and provides no incremental effectiveness result. This is a sampling-design flaw, not evidence of model saturation. See `evidence/sampling-diversity.md`.

On the 32 icons both deterministic models drew faithfully, the median SFT/base command ratio was 1.00 (95% CI 1.00–1.00). The preregistered paired median command-compression improvement was not supported.

## All icons

Deterministic results with paired-icon bootstrap 95% intervals.

| Model | F (all) | F (finished) | Faithful | Finish | Parse | Commands* | L/L_ref* | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base (strong prompt) | 0.4553 [0.3649, 0.5475] | 0.9291 [0.8839, 0.9687] | 40.0% [31.0%, 50.0%] | 49.0% [40.0%, 59.0%] | 49.0% [40.0%, 59.0%] | 7.0 [7.0, 8.0] | 1.0000 [1.0000, 1.0000] | 3108.85 [2881.9, 3316.9] |
| SFT | 0.9465 [0.9225, 0.9635] | 0.9561 [0.9454, 0.9655] | 68.0% [60.0%, 75.0%] | 99.0% [97.0%, 100.0%] | 99.0% [97.0%, 100.0%] | 6.0 [6.0, 6.5] | 1.0000 [1.0000, 1.0000] | 73.9 [71.1, 76.8] |
| RS-SFT | null | null | null | null | null | null | null | null |

*Commands and L/L_ref condition on parseable output. Failed draws remain in all-icon fidelity, faithful share, finish, and parse denominators. Output tokens count returned response tokens, including reasoning. A failed transport attempt's actual tokens remain unknown; its full reservation is charged separately, and all attempts are retained. Per-colour IoU conditions on valid outputs with a nonempty colour union. Paired differences, subset sizes, undefined-bootstrap shares, and stochastic diagnostics are in the evidence records.

## New instances

Deterministic results with paired-icon bootstrap 95% intervals.

| Model | F (all) | F (finished) | Faithful | Finish | Parse | Commands* | L/L_ref* | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base (strong prompt) | 0.5117 [0.3475, 0.6652] | 0.9696 [0.9193, 0.9967] | 47.2% [30.6%, 63.9%] | 52.8% [36.1%, 69.4%] | 52.8% [36.1%, 69.4%] | 8.0 [7.0, 8.0] | 1.0000 [1.0000, 1.0000] | 3018.3055555555557 [2653.1, 3366.4] |
| SFT | 0.9983 [0.9967, 0.9995] | 0.9983 [0.9967, 0.9995] | 100.0% [100.0%, 100.0%] | 100.0% [100.0%, 100.0%] | 100.0% [100.0%, 100.0%] | 7.0 [6.0, 8.0] | 1.0000 [1.0000, 1.0000] | 79.58333333333333 [74.7, 84.4] |
| RS-SFT | null | null | null | null | null | null | null | null |

*Commands and L/L_ref condition on parseable output. Failed draws remain in all-icon fidelity, faithful share, finish, and parse denominators. Output tokens count returned response tokens, including reasoning. A failed transport attempt's actual tokens remain unknown; its full reservation is charged separately, and all attempts are retained. Per-colour IoU conditions on valid outputs with a nonempty colour union. Paired differences, subset sizes, undefined-bootstrap shares, and stochastic diagnostics are in the evidence records.

## Held-out palettes and positions

Deterministic results with paired-icon bootstrap 95% intervals.

| Model | F (all) | F (finished) | Faithful | Finish | Parse | Commands* | L/L_ref* | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base (strong prompt) | 0.4107 [0.2534, 0.5653] | 0.8761 [0.7570, 0.9717] | 34.4% [18.8%, 50.0%] | 46.9% [31.2%, 62.5%] | 46.9% [31.2%, 62.5%] | 7.0 [2.0, 8.0] | 1.0000 [0.4000, 1.0000] | 3122.5 [2673.6, 3523.2] |
| SFT | 0.9095 [0.8771, 0.9377] | 0.9095 [0.8771, 0.9377] | 37.5% [18.8%, 53.1%] | 100.0% [100.0%, 100.0%] | 100.0% [100.0%, 100.0%] | 6.0 [5.0, 7.0] | 1.0000 [0.9375, 1.0000] | 75.375 [70.2, 80.9] |
| RS-SFT | null | null | null | null | null | null | null | null |

*Commands and L/L_ref condition on parseable output. Failed draws remain in all-icon fidelity, faithful share, finish, and parse denominators. Output tokens count returned response tokens, including reasoning. A failed transport attempt's actual tokens remain unknown; its full reservation is charged separately, and all attempts are retained. Per-colour IoU conditions on valid outputs with a nonempty colour union. Paired differences, subset sizes, undefined-bootstrap shares, and stochastic diagnostics are in the evidence records.

## Held-out families: duck and cactus

Deterministic results with paired-icon bootstrap 95% intervals.

| Model | F (all) | F (finished) | Faithful | Finish | Parse | Commands* | L/L_ref* | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base (strong prompt) | 0.4364 [0.2740, 0.5923] | 0.9310 [0.8559, 0.9936] | 37.5% [21.9%, 53.1%] | 46.9% [31.2%, 65.6%] | 46.9% [31.2%, 65.6%] | 7.0 [7.0, 7.0] | 1.0000 [1.0000, 1.0000] | 3197.0625 [2812.5, 3556.8] |
| SFT | 0.9253 [0.8593, 0.9645] | 0.9551 [0.9421, 0.9665] | 62.5% [46.9%, 78.1%] | 96.9% [90.6%, 100.0%] | 96.9% [90.6%, 100.0%] | 5.0 [5.0, 6.0] | 1.0000 [0.8000, 1.0000] | 66.03125 [61.3, 71.1] |
| RS-SFT | null | null | null | null | null | null | null | null |

*Commands and L/L_ref condition on parseable output. Failed draws remain in all-icon fidelity, faithful share, finish, and parse denominators. Output tokens count returned response tokens, including reasoning. A failed transport attempt's actual tokens remain unknown; its full reservation is charged separately, and all attempts are retained. Per-colour IoU conditions on valid outputs with a nonempty colour union. Paired differences, subset sizes, undefined-bootstrap shares, and stochastic diagnostics are in the evidence records.

## Fidelity versus commands

![Fidelity versus command count](figures/fidelity-commands.png)

Each dot is one deterministic parseable icon. Parse failures are counted in each legend rather than plotted as zero-command wins.

## Cost and limitations

Pixel Miser's charged estimate is $4.75715044, including the safety margin and conservative rejection charges. Pending reservations: $0.00000000. This is the project's own usage estimate, not the shared account balance. See COSTS.md.

This is a small generated-art pilot. The reference programs are pruned, not proven optimal. Development resolution selection was exploratory. Bootstrap intervals are descriptive; no multiplicity correction or claim about arbitrary artwork is made. Missing models remain null. A faithful base drawing may already be compact; the demo shows its real program without inventing a messy baseline.

Reproduce: `.venv/bin/python -m results`; every reported number is registered by `.venv/bin/python scripts/number_registry.py` in NUMBERS.md. The data manifests and prompt are retained in data/ and prompt.md. PREREG.md summarizes the scientific protocol and its pre-baseline amendment.

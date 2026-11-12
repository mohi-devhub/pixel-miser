<!-- Purpose: summarize the scientific protocol used for the Pixel Miser pilot. -->
<!-- Scope: publication copy of the design and pre-baseline amendment, without operator or account notes. -->
# Pilot protocol

This is the scientific protocol summary for a single generated-art pilot. Exploratory development results informed a pre-baseline amendment. The pilot is descriptive, not a powered confirmatory study.

## Data and frozen inputs

Generate all artwork in code. Train on spaceship, mushroom, robot, house, tree, and fish. Keep duck and cactus unseen during fitting. Evaluate 100 locked icons: 36 new instances, 32 new palettes/positions, and 32 held-out-family icons. Preserve disjoint geometry and image hashes across development, training, and test manifests.

Freeze the strong prompt, worked example, model effort, 4,096 output cap, generator, raster semantics, and manifests before the baseline. Inputs use a 256-square nearest-neighbour upscale of the 32-square target. The source and data hashes are in data/lock.md.

## Pre-baseline amendment

The exploratory paired comparison used ten development icons. It supported retaining the smaller input. Frequent output truncation motivated the following endpoint change before any locked baseline response was collected:

- Primary: finish rate and faithful share.
- Co-primary: all output tokens, including reasoning and program text.
- Secondary: drawing-command count relative to the generator reference and paired model output.

Truncation is an endpoint. It is not a stop condition. SFT targets contain only the reference fenced pixel block and its stop boundary, without reasoning. The strong input prompt remains the same across base and SFT.

## Scoring and comparisons

Fidelity F is the fraction of exactly matching pixels. Unparseable programs score zero. Faithful means F ≥ 0.95. Count failures in the all-icon denominators; report conditional statistics explicitly. Also report per-colour IoU, parse rate, output tokens, and command counts.

Use one deterministic response and four stochastic returns per icon. Average stochastic returns within each icon; oracle selection cannot replace the deterministic result. A later audit found every stochastic group token-identical, invalidating the intended independent-search diagnostics. The deterministic comparison is unaffected.

Use 2,000 paired bootstrap resamples of whole icons within each stratum, seed 1729, and percentile 95% intervals. Preserve paired responses in every resample. Report all strata, including held-out families, separately. Report undefined statistics honestly. Command-compression inference requires at least 20 jointly faithful icons.

The SFT direct-answer composite requires:

- A finish-rate gain of at least ten percentage points, with a nonnegative lower paired confidence bound.
- Faithful share no lower as a point estimate, with lower paired confidence bound at least minus five percentage points.
- Mean fidelity within 0.01 of base, for both the point estimate and lower paired confidence bound.
- Mean output tokens at most 0.80 times base, with upper ratio confidence bound below one.

Assess command reduction on the subset where both models are faithful. A compact wrong program is not a success. Report SFT gains separately from incremental post-training gains.

## Reward and stopping

Below F = 0.95, reward is F. For faithful finished responses, add token and command bonuses, each weighted 0.25, relative to per-family development-base medians. Missing denominators disable the corresponding bonus. Parse failures score zero. Calibration never uses held-out test data.

Use cookbook GRPO if service and storage constraints permit; otherwise use reward-selected SFT. Stop when more than half the groups have zero reward variance before filtering. Preserve failed and constant groups in the accounting. In this pilot all rejection-sampling groups had zero variance and no further fitting occurred. This does not establish model saturation or incremental RS-SFT effectiveness.

Enforce the configured project budget and phase caps, including the 50% financial margin. Charge full reservations for transport and client failures with unknown actual usage, permit at most one newly reserved retry, and stop above a 5% phase failure share. Inspect storage before checkpoint saves.

## Reporting

Publish null and negative outcomes, paired subset sizes, descriptive confidence intervals, and held-out-family results. Reference programs are compact generator programs, not proven optima. The demo must use saved programs and the same NumPy rasterizer as scoring. Never invent a messy base drawing or repair evaluated model output. Every reported numerical result must resolve to NUMBERS.md and an offline reproduction command.

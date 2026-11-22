# Pixel Miser

## Overview

**Finish rate rose from 49% to 99%, and mean output fell from 3,109 to 74 tokens per icon.** On 100 locked, generated pixel-art icons, block-only supervised fine-tuning (SFT) improved how often Inkling 2 Small finished a drawing program within the output cap. The headline token counts are rounded. The table below gives the exact saved means.

Pixel Miser started as an attempt to reduce drawing commands. **Command count did not improve over the prompted base.** On the 32 icons both model variants drew faithfully, the paired median SFT/base command ratio was **1.00**. A ratio of 1.00 means the median icon-by-icon comparison showed no reduction in drawing commands. The token savings measure the full response, including reasoning and program text.

[Interactive demo](demo/index.html) · [Saved rollouts](examples/README.md) · [Pilot statistics and confidence intervals](RESULTS.md) · [Protocol](PREREG.md)

## Task and environment

The model sees a 32×32 target enlarged to 256×256 by nearest-neighbour scaling and emits one fenced program using `rect`, `line`, `circle`, and `px`. The canvas has eight named foreground colours plus background. The parser accepts up to 256 commands, and a NumPy renderer scores exact pixel agreement. A faithful result matches at least 95% of pixels. A finish is parseable and does not hit the 4,096-token output cap. Parse failures get zero fidelity.

The training pool comes from six generated families. The locked test has 36 new instances, 32 icons with new palettes and positions, and 32 icons from two held-out families, duck and cactus. Development, training, and locked test manifests have disjoint geometry and image hashes. The project uses generated artwork throughout. [Generator](gen.py), [data manifests and license](data/README.md), [frozen inputs](data/lock.md)

## Method

Both model variants use `thinkingmachines/Inkling-2-Small` on Tinker, the same strong system prompt with one image/program example, effort `0.0`, and the same deterministic evaluation settings. SFT used one pass over 1,290 generated image/program pairs with LoRA rank 8 and batch size 32. Only the final fenced reference program and its stop boundary received supervised loss. The reference programs were pruned by removing commands whose absence leaves the raster unchanged. [Prompt](prompt.md), [SFT code](sft.py), [configuration](experiment.toml), [SFT preflight](evidence/sft-preflight.md)

Pixel Miser reuses the Cookbook's supervised image-training workflow with drawing programs as targets and a renderer as the evaluator. Primitive Pictures fits geometric shapes iteratively against a target raster. Pixel Miser tests whether a vision-language model can generate a program for a fixed palette and primitive set. [Tinker Cookbook image recipe](https://github.com/thinking-machines-lab/tinker-cookbook/tree/main/tinker_cookbook/recipes/vlm_classifier), [Primitive Pictures](https://github.com/fogleman/primitive)

Both rectangle heuristics take the same 32×32 raster as palette indices and use the same parser and 256-command cap. **Run merge** scans for maximal same-colour horizontal runs, skips background, and joins runs on consecutive rows when their colour, starting column, and width are identical. The scan is greedy and produces disjoint rectangles. **Overlap merge** starts with those boxes and paints foreground colours in descending order of visible area, with ties resolved by palette order. It greedily replaces the first eligible pair of same-colour boxes with their bounding box. Added pixels may cover regions of a colour drawn later. Both algorithms can miss shorter rectangle programs. The canvas already starts filled with `bg`, so an explicit `bg` fill adds a command. [Rectangle heuristics](rectangle_baseline.py), [evaluation](submission.py)

## Results vs baselines

The prompted base and SFT columns use the saved deterministic responses. The rectangle columns come from offline evaluation of the same 100 icons. Finish, faithful share, exact matches, and fidelity include the full test set. Median command count uses parseable outputs within each method. Output tokens count the full returned model sequence, including reasoning.

| Metric | Prompted base | Block-only SFT | Run merge | Overlap merge |
| --- | ---: | ---: | ---: | ---: |
| Finish rate | 49% | 99% | 100% | 100% |
| Faithful share | 40% | 68% | 100% | 100% |
| Exact pixel matches | 17/100 | 34/100 | 100/100 | 100/100 |
| Mean pixel fidelity | 0.455283203125 | 0.946513671875 | 1.0 | 1.0 |
| Parse failures | 51/100 | 1/100 | 0/100 | 0/100 |
| Median drawing commands among parseable outputs | 7 | 6 | 19 | 8 |
| Mean output tokens | 3,108.85 | 73.9 | N/A | N/A |

The 7 and 6 command medians use different sets of parseable icons. On the same 32 jointly faithful model outputs, the paired ratio was `1.00` with a 95% bootstrap interval of `1.00–1.00`. Both rectangle heuristics exactly redrew every icon with no command-cap failures. Allowing overlap reduced the rectangle count on all 100 icons. The model can also use `line`, `circle`, and `px`. [Saved pilot statistics](evidence/final-statistics.md), [offline summary](results/submission-summary.json), [per-icon data](results/locked-icons.csv), [run-merge programs](results/rectangle-programs.json), [overlap-merge programs](results/overlapping-rectangle-programs.json)

![Finish, faithful share, exact matches, and command counts for the four methods](figures/rectangle-baseline.png)

In the command panel, each dot is one icon and the horizontal lines mark the medians. All four methods are shown on the same 32 icons, so the rectangle medians in this panel use a smaller set than the table.

### Paired command counts against the rectangle heuristics

**On icons SFT got exactly right, its programs were more compact than the original run-merging heuristic.** With overlapping rectangles, the paired median ratio was 1.0 in both subsets. The exact subset contains only full pixel matches. The faithful subset includes those exact matches and the remaining icons with at least 95% matching pixels.

Each pair compares SFT commands divided by heuristic commands for the same icon. The 95% percentile intervals use 2,000 paired icon resamples within the locked test strata with seed `1729`. [Paired results](results/submission-summary.json), [per-icon data](results/locked-icons.csv)

| Heuristic | SFT subset | Median ratio | 95% bootstrap interval | SFT fewer | Equal | SFT more |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| Run merge | Exact (34) | 0.4327485380116959 | [0.3904761904761905, 0.45555555555555555] | 34 | 0 | 0 |
| Run merge | Faithful (68) | 0.4166666666666667 | [0.3904761904761905, 0.4444444444444444] | 68 | 0 | 0 |
| Overlap merge | Exact (34) | 1.0 | [1.0, 1.0] | 10 | 24 | 0 |
| Overlap merge | Faithful (68) | 1.0 | [0.7142857142857143, 1.0] | 31 | 37 | 0 |

SFT reached 100% faithful share on new instances, 37.5% on new palettes and positions, and 62.5% on held-out families. Of the 51 base parse failures, all hit the output cap without producing the required closed program block. The sole SFT parse failure was a colour or integer error. Exact matches, per-stratum failure counts, and foreground accuracy give separate views of fidelity. [Pilot results](RESULTS.md), [offline summary](results/submission-summary.json)

The offline checks found zero parseable blank renders and zero parseable programs with clipped commands across the four methods. The blank and one-pixel controls earned zero length bonuses on the locked set. Those checks cover two simple failure modes of the scoring rule. [Scorer](reward.py), [offline summary](results/submission-summary.json)

![Finish rate and faithful share by stratum with 95% icon-bootstrap intervals](figures/benchmark.png)

[Output-token distribution](figures/tokens.png) · [Fidelity versus commands by stratum](figures/fidelity-commands.png)

## LR sweep

The only fitted SFT condition used `0.0001`. The pilot did not sweep learning rates or establish that this setting was optimal. [SFT preflight](evidence/sft-preflight.md)

## Raw examples (including failures)

The [rollout gallery](examples/README.md) presents 16 saved responses from eight icons. It includes base truncation, the SFT parse failure, and parseable programs below the fidelity threshold. Each pair shows the target, rendered outputs, exact scores, command counts, and original response text.

Open [demo/index.html](demo/index.html) in a browser after cloning the repo to replay the saved commands on every locked icon. The playback clock controls the display of strokes.

## Limitations

- **Single learning rate, no sweep.** The tested SFT learning rate was `0.0001`.
- This was one SFT training run on generated icons. The paired bootstrap intervals describe variation across icons. Training-seed variance and performance on external artwork are unmeasured.
- The 4,096-token cap is part of the tested setup. Response-token counts include reasoning and do not measure inference latency. The fidelity threshold permits differences from the target, and the generator's reference program length has no optimality guarantee.
- The attempted rejection-sampling stage stopped before fitting because candidate groups returned identical token streams. The pilot has no incremental RL or rejection-sampling SFT result. [Sampling audit](evidence/sampling-diversity.md), [phase completion](evidence/phase3-complete.md)

## Reproduce

Install the pinned Python 3.12 dependencies.

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock
```

| Output | Command |
| --- | --- |
| Pilot statistics, confidence intervals, and fidelity/commands chart | `.venv/bin/python -m results` |
| Pilot finish, faithful-share, and token charts | `.venv/bin/python -m figures` |
| Rectangle baseline, offline diagnostics, comparison chart, and example gallery | `.venv/bin/python -m submission` |
| Test suite and saved-score checks | `.venv/bin/python -m verify` |
| Frozen data regeneration | `.venv/bin/python -m regenerate_data` |
| Static demo | `.venv/bin/python -m export_demo` |
| Candidate-diversity audit | `.venv/bin/python -m sampling_audit` |
| Numeric registry check | `.venv/bin/python scripts/number_registry.py --check` |

These commands use saved responses and local scoring without a Tinker account. Model collection and training use [experiment.toml](experiment.toml) and the recorded [protocol](PREREG.md). The training code is available, and checkpoint addresses and weights are private. The historical pilot cost estimate was `$4.75715044`. The offline submission follow-up spent `$0.00`. [Cost ledger](COSTS.md)

Code is available under the [MIT License](LICENSE). The generated dataset and example assets are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribute them to **Pixel Miser by M Mohith**. [Data provenance and attribution](data/README.md)

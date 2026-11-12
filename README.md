<!-- Purpose: present the Pixel Miser experiment, measured results, and reproducible demo. -->
<!-- Scope: a generated-art pilot with saved base/SFT outputs and code-based scoring. -->
# Pixel Miser

**Pixel art → drawing programs, with less output overhead.**

A post-training pilot for **Inkling 2 Small on Tinker**. The model sees a pixel-art target and returns a tiny drawing program. A NumPy renderer scores every pixel. No LLM judge, hand-edited model output, or scraped art.

![Actual target, base, and SFT programs replayed stroke by stroke](demo/gifs/instances-house-3729051.gif)

*Actual saved programs, replayed one command at a time. This example uses a fixed selection seed; it does not represent the overall finish rate. The interactive demo includes every locked test icon.*

[Results and confidence intervals](RESULTS.md) · [Demo](demo/index.html) · [Protocol](PREREG.md) · [Numbers and provenance](NUMBERS.md)

## What improved

On the same **100 locked icons**, block-only supervised fine-tuning taught the model to answer directly.

| Metric | Base, strong prompt | SFT |
| --- | ---: | ---: |
| Finished within the output cap | 49% | **99%** |
| Faithful, at least 95% of pixels match | 40% | **68%** |
| Mean output tokens, including reasoning | 3,108.85 | **73.9** |

![Finish rate and faithful share by test stratum, with 95% bootstrap confidence intervals](figures/benchmark.png)

The gain is finishing with fewer output tokens. **Paired median drawing-command counts stayed unchanged** on the icons both models drew faithfully. SFT transfer remains uneven: faithful share was **37.5%** on new palettes and positions, and **62.5%** on held-out families.

The rejection-sampling stage stopped before further fitting because every candidate group returned identical token streams. A shared seed was present; its causal role was not isolated. **There is no incremental RL or RS-SFT effectiveness result.** The deterministic base/SFT comparison remains valid.

This is a **pilot, single run** on generated art. Full per-stratum results, descriptive bootstrap intervals, failure handling, and limitations are in [RESULTS.md](RESULTS.md). Estimated pilot cost was **$4.76 including the 50% margin and conservative failure charges**; see [COSTS.md](COSTS.md).

<details>
<summary>Output-token distribution</summary>

![All deterministic output-token counts on a log scale, with medians and the cap marked](figures/tokens.png)

Every dot is a locked icon. Output tokens include reasoning and the program. The line marks the configured output cap.

</details>

<details>
<summary>An example where SFT fails</summary>

![A held-out cactus where base succeeds and SFT fails](demo/gifs/families-cactus-5729005.gif)

This held-out-family example uses the same fixed selection seed. Failures remain selectable in the demo and count in the reported metrics.

</details>

## Run the demo

Clone the repository and open the static page. No build step or credentials are needed.

```sh
git clone https://github.com/mohi-devhub/pixel-miser.git
cd pixel-miser
open demo/index.html
```

On other platforms, open `demo/index.html` in your browser. Choose any icon, play or scrub its strokes, and inspect the actual base and SFT programs. Playback shows drawing commands, not measured inference latency.

## Reproduce the saved results

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock
.venv/bin/python -m results
.venv/bin/python -m figures
.venv/bin/python -m verify
```

These commands run offline. They recompute scores and confidence intervals from saved responses, redraw the benchmark figures, and check the implementation and frozen inputs.

| Output | Command |
| --- | --- |
| Regenerate the original data and check its hashes | `.venv/bin/python -m regenerate_data` |
| Rebuild the demo and seeded GIFs | `.venv/bin/python -m export_demo` |
| Inspect duplicated candidate groups | `.venv/bin/python -m sampling_audit` |
| Rebuild the numeric registry | `.venv/bin/python scripts/number_registry.py` |
| Check the registry | `.venv/bin/python scripts/number_registry.py --check` |

## How it works

The canvas is **32×32**, with eight named foreground colours and a background. The model emits `rect`, `line`, `circle`, and `px` commands in one fenced block. Output is parsed, never executed. Fidelity is exact pixel agreement; command and token bonuses apply only after the fidelity gate.

The generator supplies original icons and reference programs. Spaceship, mushroom, robot, house, tree, and fish are training families; duck and cactus are held out. Separate tests vary palettes and positions. SFT uses reference programs without reasoning text and reuses the cookbook image-training loop.

| Code | Role |
| --- | --- |
| [dsl.py](dsl.py), [gen.py](gen.py), [reward.py](reward.py) | Safe drawing language, generated data, and scoring |
| [baseline.py](baseline.py), [sft.py](sft.py) | Sampling and cookbook-based image SFT |
| [posttrain.py](posttrain.py), [rl.py](rl.py) | Reward selection and the unexercised image-GRPO adapter |
| [results.py](results.py), [figures.py](figures.py), [verify.py](verify.py) | Offline analysis, plots, and verification |
| [data/](data/), [evidence/](evidence/) | Frozen generated data, saved outputs, and measurements |

Training code is included; trained checkpoint addresses and weights are not distributed. New service runs require your own account and budget. Credentials belong only in an ignored `.env` file using `TINKER_API_KEY`. The published pilot stopped at its variance gate; its shared-seed candidate search should not be reused as an independent sampling strategy.

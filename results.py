# Purpose: reproduce paired bootstrap intervals, charts, and the final pilot report.
# Scope: local locked receipts only; never sample, fit, or infer missing model results.
import json
import statistics

import numpy as np

from artifacts import ROOT, now, read_record, write_record
from baseline import measures
from budget import CFG, totals

KEYS = (
    "mean_F",
    "faithful_share",
    "parse_rate",
    "finish_rate",
    "truncation_rate",
    "conditional_mean_F",
    "median_commands",
    "median_L_over_ref",
    "mean_output_tokens",
)


def display_model(name):
    if name == "base":
        return "Base (strong prompt)"
    if name == "sft":
        return "SFT"
    path = ROOT / "evidence/phase3-mode.md"
    return read_record(path)["mode"] if path.exists() else "GRPO"


def receipt_map(name):
    path = ROOT / f"evidence/{name}-progress.md"
    if not path.exists():
        return None
    rows = read_record(path)
    lookup = {(r["icon_id"], r["temperature"]): r for r in rows}
    icons = read_record(ROOT / "data/test.md")
    if not all(
        (r["id"], t) in lookup
        and lookup[(r["id"], t)]["status"] in ("completed", "failed_terminal")
        for r in icons
        for t in (0.0, 0.8)
    ):
        return None
    return lookup


def interval(values):
    valid = [v for v in values if v is not None and np.isfinite(v)]
    return {
        "ci95": [float(v) for v in np.quantile(valid, [0.025, 0.975])]
        if valid
        else None,
        "undefined_share": 1 - len(valid) / len(values),
    }


def compare(samples, metrics, left, right):
    a, b = metrics[left], metrics[right]
    paired = [
        (x, y)
        for x, y in zip(samples[left], samples[right])
        if x["faithful"] and y["faithful"] and x["L"] and y["L"]
    ]
    return {
        "finish_gain": b["finish_rate"] - a["finish_rate"],
        "faithful_gain": b["faithful_share"] - a["faithful_share"],
        "mean_F_gain": b["mean_F"] - a["mean_F"],
        "output_token_ratio": b["mean_output_tokens"] / a["mean_output_tokens"]
        if a["mean_output_tokens"] is not None and b["mean_output_tokens"] is not None
        else None,
        "joint_faithful_n": len(paired),
        "joint_command_ratio": statistics.median(y["L"] / x["L"] for x, y in paired)
        if paired
        else None,
    }


def bootstrap_indices(records, rng):
    indices = []
    for stratum in sorted({r["stratum"] for r in records}):
        positions = [i for i, r in enumerate(records) if r["stratum"] == stratum]
        indices.extend(
            rng.choice(positions, size=len(positions), replace=True).tolist()
        )
    return indices


def compute():
    icons = read_record(ROOT / "data/test.md")
    maps = {name: receipt_map(name) for name in ("base", "sft", "rl")}
    maps = {name: value for name, value in maps.items() if value}
    if "base" not in maps:
        raise RuntimeError("complete locked baseline required")
    report = {
        "at": now(),
        "bootstrap_resamples": CFG["analysis"]["bootstrap_resamples"],
        "bootstrap_seed": CFG["analysis"]["seed"],
        "cost": totals(),
        "models": {},
        "comparisons": {},
        "absent_models": [n for n in ("sft", "rl") if n not in maps],
    }
    for stratum in ("all", "instances", "palettes_positions", "families"):
        records = [r for r in icons if stratum == "all" or r["stratum"] == stratum]
        samples = {
            name: [lookup[(r["id"], 0.0)]["samples"][0] for r in records]
            for name, lookup in maps.items()
        }
        point = {name: measures(data) for name, data in samples.items()}
        estimates = {name: {key: [] for key in KEYS} for name in samples}
        pairs = [
            (a, b)
            for a, b in (("base", "sft"), ("sft", "rl"), ("base", "rl"))
            if a in samples and b in samples
        ]
        comparisons = {f"{b}_vs_{a}": compare(samples, point, a, b) for a, b in pairs}
        pair_estimates = {
            pair: {key: [] for key in values} for pair, values in comparisons.items()
        }
        rng = np.random.default_rng(CFG["analysis"]["seed"])
        for _ in range(CFG["analysis"]["bootstrap_resamples"]):
            positions = bootstrap_indices(records, rng)
            drawn = {
                name: [data[i] for i in positions] for name, data in samples.items()
            }
            metrics = {name: measures(data) for name, data in drawn.items()}
            for name, values in metrics.items():
                for key, value in values.items():
                    if key in KEYS:
                        estimates[name][key].append(value)
            for a, b in pairs:
                for key, value in compare(drawn, metrics, a, b).items():
                    pair_estimates[f"{b}_vs_{a}"][key].append(value)
        for name, values in point.items():
            colour_iou = {}
            for colour in samples[name][0]["colour_iou"]:
                present = [
                    s["colour_iou"][colour]
                    for s in samples[name]
                    if s["colour_iou"][colour] is not None
                ]
                colour_iou[colour] = float(np.mean(present)) if present else None
            report["models"].setdefault(name, {})[stratum] = {
                "point": values,
                "intervals": {key: interval(estimates[name][key]) for key in KEYS},
                "mean_colour_iou": colour_iou,
                "mean_foreground_accuracy": float(
                    np.mean([s["foreground_accuracy"] or 0 for s in samples[name]])
                ),
                "joint_faithful_families": {
                    f: sum(
                        r["family"] == f
                        and all(data[i]["faithful"] for data in samples.values())
                        for i, r in enumerate(records)
                    )
                    for f in sorted({r["family"] for r in records})
                },
            }
        for pair, values in comparisons.items():
            report["comparisons"].setdefault(pair, {})[stratum] = {
                "point": values,
                "intervals": {k: interval(pair_estimates[pair][k]) for k in values},
                "command_inference_sufficient": values["joint_faithful_n"]
                >= CFG["analysis"]["minimum_joint_faithful_icons"],
            }
    verdict = {}
    for pair, strata in report["comparisons"].items():
        verdict[pair] = {}
        for stratum, evidence in strata.items():
            point, cis = evidence["point"], evidence["intervals"]

            def lower(key):
                return cis[key]["ci95"][0]

            def upper(key):
                return cis[key]["ci95"][1]

            if (
                point["output_token_ratio"] is None
                or cis["output_token_ratio"]["ci95"] is None
            ):
                passed = False
            elif pair == "sft_vs_base":
                passed = (
                    point["finish_gain"] >= 0.10
                    and lower("finish_gain") >= 0
                    and point["faithful_gain"] >= 0
                    and lower("faithful_gain") >= -0.05
                    and lower("mean_F_gain") >= -0.01
                    and point["mean_F_gain"] >= -0.01
                    and point["output_token_ratio"] <= 0.80
                    and upper("output_token_ratio") < 1
                )
            else:
                passed = (
                    lower("finish_gain") >= -0.05
                    and lower("faithful_gain") >= -0.05
                    and lower("mean_F_gain") >= -0.01
                    and upper("output_token_ratio") < 1
                )
            verdict[pair][stratum] = {"preregistered_token_success": bool(passed)}
    report["verdict"] = verdict
    write_record(
        ROOT / "evidence/final-statistics.md",
        report,
        "Keep all paired bootstrap estimates and undefined interval shares.",
    )
    return report, icons, maps


def chart(icons, maps):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(13, 4), sharey=True)
    colours = {"base": "#675fa1", "sft": "#078366", "rl": "#d26624"}
    for ax, stratum in zip(axes, ("instances", "palettes_positions", "families")):
        for name, lookup in maps.items():
            valid, failed = [], 0
            for r in icons:
                if r["stratum"] != stratum:
                    continue
                sample = lookup[(r["id"], 0.0)]["samples"][0]
                if sample["L"] is None:
                    failed += 1
                else:
                    valid.append(sample)
            ax.scatter(
                [s["L"] for s in valid],
                [s["F"] for s in valid],
                alpha=0.65,
                s=24,
                color=colours[name],
                label=f"{display_model(name)} ({failed} parse failures)",
            )
        ax.axhline(
            0.95, color="#888888", ls="--", lw=1, label="Faithful threshold (95%)"
        )
        ax.set(title=stratum.replace("_", " / "), xlabel="Valid commands")
        ax.legend(fontsize=8, loc="lower left")
        ax.set_ylim(-0.03, 1.03)
    axes[0].set_ylabel("Exact pixel fidelity F")
    fig.suptitle(
        "Pixel Miser pilot · deterministic outputs; parse failures have no command count"
    )
    fig.tight_layout()
    path = ROOT / "figures/fidelity-commands.png"
    path.parent.mkdir(exist_ok=True)
    fig.savefig(path, dpi=180)
    plt.close(fig)


def cell(evidence, key, percentage=False):
    value = evidence["point"][key]
    if value is None:
        return "null"
    scale = 100 if percentage else 1
    suffix = "%" if percentage else ""
    bounds = evidence["intervals"][key]["ci95"]
    digits = 4 if key in ("mean_F", "conditional_mean_F", "median_L_over_ref") else 1

    def fmt(number):
        return f"{number * scale:.{digits}f}{suffix}"

    point = str(value) if key == "mean_output_tokens" else fmt(value)
    return f"{point} [{fmt(bounds[0])}, {fmt(bounds[1])}]" if bounds else point


def main():
    report, icons, maps = compute()
    chart(icons, maps)
    content = [
        "<!-- Purpose: report the pilot's observed outcomes and limits. -->",
        "<!-- Scope: locked generated tests, code scoring, paired bootstrap intervals, and own usage. -->",
        "# Pixel Miser pilot",
        "",
        "Inputs were frozen at 256×256 after the exploratory development comparison. The baseline and each completed trained model use the same strong prompt, effort, output cap, icons, and sampling design. Truncation is an endpoint. All metrics include failures unless explicitly conditional.",
        "",
    ]
    if "sft_vs_base" in report["verdict"]:
        passed = report["verdict"]["sft_vs_base"]["all"]["preregistered_token_success"]
        content += [
            f"The SFT direct-answer composite {'met' if passed else 'did not meet'} the prespecified success rule. See estimates below; command compression is secondary.",
            "",
        ]
    if "rl" not in maps:
        stop = ROOT / "evidence/rl-stop.md"
        content += [
            f"{display_model('rl')} evaluation is null. "
            + (
                read_record(stop)["reason"]
                if stop.exists()
                else "Phase 3 has not produced a complete evaluated checkpoint."
            ),
            "",
        ]
    diversity_path = ROOT / "evidence/sampling-diversity.md"
    if diversity_path.exists():
        content += [
            "The candidate-diversity audit invalidated the intended independent four-draw stochastic diagnostics: every multi-sample group returned identical token streams. Calls shared a fixed seed; its causal role was not isolated. Deterministic primary comparisons are unaffected. RS-SFT stopped before fitting and provides no incremental effectiveness result. This is a sampling-design flaw, not evidence of model saturation. See `evidence/sampling-diversity.md`.",
            "",
        ]
    if "sft_vs_base" in report["comparisons"]:
        paired = report["comparisons"]["sft_vs_base"]["all"]
        ratio = paired["point"]["joint_command_ratio"]
        bounds = paired["intervals"]["joint_command_ratio"]["ci95"]
        content += [
            f"On the {paired['point']['joint_faithful_n']} icons both deterministic models drew faithfully, the median SFT/base command ratio was {ratio:.2f} (95% CI {bounds[0]:.2f}–{bounds[1]:.2f}). The preregistered paired median command-compression improvement was not supported."
            if ratio is not None and bounds
            else "Paired faithful command comparison is undefined.",
            "",
        ]
    for stratum, title in (
        ("all", "All icons"),
        ("instances", "New instances"),
        ("palettes_positions", "Held-out palettes and positions"),
        ("families", "Held-out families: duck and cactus"),
    ):
        content += [
            f"## {title}",
            "",
            "Deterministic results with paired-icon bootstrap 95% intervals.",
            "",
            "| Model | F (all) | F (finished) | Faithful | Finish | Parse | Commands* | L/L_ref* | Output tokens |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
        for name in ("base", "sft", "rl"):
            if name not in maps:
                content.append(
                    f"| {display_model(name)} | null | null | null | null | null | null | null | null |"
                )
                continue
            evidence = report["models"][name][stratum]
            content.append(
                "| "
                + display_model(name)
                + " | "
                + " | ".join(
                    cell(
                        evidence,
                        k,
                        k in ("faithful_share", "finish_rate", "parse_rate"),
                    )
                    for k in (
                        "mean_F",
                        "conditional_mean_F",
                        "faithful_share",
                        "finish_rate",
                        "parse_rate",
                        "median_commands",
                        "median_L_over_ref",
                        "mean_output_tokens",
                    )
                )
                + " |"
            )
        content += [
            "",
            "*Commands and L/L_ref condition on parseable output. Failed draws remain in all-icon fidelity, faithful share, finish, and parse denominators. Output tokens count returned response tokens, including reasoning. A failed transport attempt's actual tokens remain unknown; its full reservation is charged separately, and all attempts are retained. Per-colour IoU conditions on valid outputs with a nonempty colour union. Paired differences, subset sizes, undefined-bootstrap shares, and stochastic diagnostics are in the evidence records.",
            "",
        ]
    content += [
        "## Fidelity versus commands",
        "",
        "![Fidelity versus command count](figures/fidelity-commands.png)",
        "",
        "Each dot is one deterministic parseable icon. Parse failures are counted in each legend rather than plotted as zero-command wins.",
        "",
        "## Cost and limitations",
        "",
        f"Pixel Miser's charged estimate is ${report['cost']['charged_usd']:.8f}, including the safety margin and conservative rejection charges. Pending reservations: ${report['cost']['reserved_usd']:.8f}. This is the project's own usage estimate, not the shared account balance. See COSTS.md.",
        "",
        "This is a small generated-art pilot. The reference programs are pruned, not proven optimal. Development resolution selection was exploratory. Bootstrap intervals are descriptive; no multiplicity correction or claim about arbitrary artwork is made. Missing models remain null. A faithful base drawing may already be compact; the demo shows its real program without inventing a messy baseline.",
        "",
        "Reproduce: `.venv/bin/python -m results`; every reported number is registered by `.venv/bin/python scripts/number_registry.py` in NUMBERS.md. The data manifests and prompt are retained in data/ and prompt.md. PREREG.md summarizes the scientific protocol and its pre-baseline amendment.",
    ]
    (ROOT / "RESULTS.md").write_text("\n".join(content) + "\n")
    print(
        json.dumps(
            {
                "models": list(maps),
                "verdict": report["verdict"],
                "cost": report["cost"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

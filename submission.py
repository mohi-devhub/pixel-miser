import csv
import json
import re
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

from artifacts import ROOT, read_record
from baseline import measures
from budget import CFG
from dsl import COLOURS, SIDE, Command, fenced, parse, render
from figures import submission_chart
from gen import rgb_image, target
from rectangle_baseline import merge_overlapping_rectangles, merge_rectangles
from results import bootstrap_indices, compare, interval, receipt_map
from reward import score, training_reward

RECTANGLE_METHODS = {
    "rectangles": merge_rectangles,
    "overlapping_rectangles": merge_overlapping_rectangles,
}
MODELS = ("base", "sft", *RECTANGLE_METHODS)
STRATA = ("instances", "palettes_positions", "families")


def rectangle_sample(icon, raster, merge):
    text = fenced(merge(raster))
    return {
        "text": text,
        "output_tokens": None,
        "stop_reason": "algorithm_complete",
        **score(text, raster, icon["L_ref"]),
    }


def per_icon(icon, raster, model, sample):
    program = parse(sample["text"])
    predicted = render(program)
    foreground = int(np.count_nonzero(predicted))
    return {
        "icon_id": icon["id"],
        "stratum": icon["stratum"],
        "family": icon["family"],
        "method": model,
        "reference_commands": icon["L_ref"],
        "fidelity": sample["F"],
        "faithful": sample["faithful"],
        "exact_match": sample["F"] == 1.0,
        "finished": sample["parse_ok"] and sample["stop_reason"] != "length",
        "parse_ok": sample["parse_ok"],
        "parse_error": sample["error"],
        "stop_reason": sample["stop_reason"],
        "commands": sample["L"],
        "attempted_commands": sample["attempted_commands"],
        "clipped_commands": program.invalid_lines if program.parse_ok else None,
        "invalid_fraction": sample["invalid_fraction"],
        "output_tokens": sample["output_tokens"],
        "foreground_accuracy": sample["foreground_accuracy"],
        "target_foreground_pixels": int(np.count_nonzero(raster)),
        "render_foreground_pixels": foreground,
    }


def diagnostics(rows):
    valid = [row for row in rows if row["parse_ok"]]
    foreground_floor = CFG["dsl"]["minimum_foreground_fraction"] * SIDE**2
    return {
        "exact_matches": sum(row["exact_match"] for row in rows),
        "mean_foreground_accuracy_all_icons": float(
            np.mean([row["foreground_accuracy"] or 0 for row in rows])
        ),
        "parse_failures_by_reason": dict(
            Counter(row["parse_error"] for row in rows if not row["parse_ok"])
        ),
        "outputs_with_clipped_commands": sum(
            row["clipped_commands"] > 0 for row in valid
        ),
        "clipped_commands": sum(row["clipped_commands"] for row in valid),
        "parseable_blank_renders": sum(
            row["render_foreground_pixels"] == 0 for row in valid
        ),
        "parseable_nonblank_below_foreground_floor": sum(
            0 < row["render_foreground_pixels"] < foreground_floor for row in valid
        ),
    }


def sft_command_comparison(icons, samples):
    seed = CFG["analysis"]["seed"]
    resamples = CFG["analysis"]["bootstrap_resamples"]
    report = {"bootstrap_seed": seed, "bootstrap_resamples": resamples, "methods": {}}
    for method in RECTANGLE_METHODS:
        report["methods"][method] = {}
        for label in ("exact", "faithful"):
            cohort = [
                (icon, sft, heuristic)
                for icon, sft, heuristic in zip(icons, samples["sft"], samples[method])
                if (sft["F"] == 1.0 if label == "exact" else sft["faithful"])
            ]
            pairs = [
                entry for entry in cohort if entry[2]["F"] == 1.0 and entry[2]["L"]
            ]
            records = [icon for icon, _, _ in pairs]
            sft_lengths = np.array([sft["L"] for _, sft, _ in pairs])
            heuristic_lengths = np.array([baseline["L"] for _, _, baseline in pairs])
            ratios = sft_lengths / heuristic_lengths
            rng = np.random.default_rng(seed)
            medians = (
                [
                    float(np.median(ratios[bootstrap_indices(records, rng)]))
                    for _ in range(resamples)
                ]
                if pairs
                else []
            )
            report["methods"][method][label] = {
                "sft_cohort_n": len(cohort),
                "paired_n": len(pairs),
                "unpaired_n": len(cohort) - len(pairs),
                "median_sft_to_heuristic_ratio": float(np.median(ratios))
                if pairs
                else None,
                "ci95": interval(medians)["ci95"] if pairs else None,
                "sft_fewer": int(np.count_nonzero(sft_lengths < heuristic_lengths)),
                "sft_equal": int(np.count_nonzero(sft_lengths == heuristic_lengths)),
                "sft_more": int(np.count_nonzero(sft_lengths > heuristic_lengths)),
            }
    return report


def control_scores(icons, rasters):
    controls = {
        "background_only": fenced([]),
        "one_white_pixel": fenced([Command("px", (0, 0), "white")]),
    }
    calibration = read_record(ROOT / "evidence/calibration.md")
    results = {}
    for name, text in controls.items():
        scores = [
            score(text, raster, icon["L_ref"]) for icon, raster in zip(icons, rasters)
        ]
        gains = [
            training_reward(sample, 0, True, calibration.get(icon["family"], {}))
            - sample["F"]
            for icon, sample in zip(icons, scores)
        ]
        results[name] = {
            "program": text,
            "n": len(scores),
            "faithful_icons": sum(sample["faithful"] for sample in scores),
            "maximum_fidelity": max(sample["F"] for sample in scores),
            "icons_earning_a_length_bonus": sum(gain > 0 for gain in gains),
        }
    return results


def select_examples(icons, samples):
    choices = [
        (
            "Both faithful, new instance",
            lambda i, b, s: (
                i["stratum"] == "instances" and b["faithful"] and s["faithful"]
            ),
        ),
        (
            "Both faithful, new palette and position",
            lambda i, b, s: (
                i["stratum"] == "palettes_positions" and b["faithful"] and s["faithful"]
            ),
        ),
        (
            "Both faithful, held-out family",
            lambda i, b, s: (
                i["stratum"] == "families" and b["faithful"] and s["faithful"]
            ),
        ),
        (
            "Base truncation, faithful SFT",
            lambda i, b, s: b["stop_reason"] == "length" and s["faithful"],
        ),
        (
            "Faithful base, SFT parse failure",
            lambda i, b, s: b["faithful"] and not s["parse_ok"],
        ),
        (
            "SFT below the fidelity threshold, new palette and position",
            lambda i, b, s: (
                i["stratum"] == "palettes_positions"
                and s["parse_ok"]
                and not s["faithful"]
            ),
        ),
        (
            "SFT below the fidelity threshold, held-out family",
            lambda i, b, s: (
                i["stratum"] == "families" and s["parse_ok"] and not s["faithful"]
            ),
        ),
        (
            "Base parseable but below the fidelity threshold",
            lambda i, b, s: b["parse_ok"] and not b["faithful"],
        ),
    ]
    selected = {}
    for label, matches in choices:
        icon, base, sft = next(
            (icon, base, sft)
            for icon, base, sft in zip(icons, samples["base"], samples["sft"])
            if icon["id"] not in selected and matches(icon, base, sft)
        )
        selected[icon["id"]] = (label, icon, base, sft)
    return selected.values()


def save_examples(icons, samples):
    folder = ROOT / "examples/rollouts"
    folder.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Saved rollouts",
        "",
        "These 16 deterministic model responses come from eight locked test icons. For each case below, the export takes the first unused matching icon in manifest order. The selection illustrates outcomes and includes deliberate failure cases.",
        "",
        "Images show the target, prompted base, and SFT from left to right. If the parser rejects a program, the renderer returns a blank canvas. The response files preserve the original saved text. Fidelity is the fraction of exactly matching pixels.",
        "",
    ]
    for label, icon, base, sft in select_examples(icons, samples):
        icon_id = icon["id"]
        palette = np.array(
            [icon["palette"][colour] for colour in COLOURS], dtype=np.uint8
        )
        strip = np.concatenate(
            (
                rgb_image(icon),
                palette[render(base["text"])],
                palette[render(sft["text"])],
            ),
            axis=1,
        )
        Image.fromarray(strip).resize((480, 160), Image.Resampling.NEAREST).save(
            folder / f"{icon_id}.png"
        )
        lines += [
            f"## {label}",
            "",
            f"`{icon_id}`",
            "",
            f"![Target, prompted base, and SFT](rollouts/{icon_id}.png)",
            "",
            "| Method | Fidelity | Commands | Output tokens | Outcome | Raw response |",
            "| --- | ---: | ---: | ---: | --- | --- |",
        ]
        for name, sample in (("base", base), ("sft", sft)):
            filename = f"{icon_id}-{name}.txt"
            (folder / filename).write_text(sample["text"], encoding="utf-8")
            outcome = sample["error"] or (
                "Faithful" if sample["faithful"] else "Below fidelity threshold"
            )
            if sample["stop_reason"] == "length":
                outcome = f"Truncated ({outcome})"
            commands = sample["L"] if sample["L"] is not None else "—"
            lines.append(
                f"| {'Prompted base' if name == 'base' else 'SFT'} | {sample['F']} | {commands} | {sample['output_tokens']} | {outcome} | [Text](rollouts/{filename}) |"
            )
        lines.append("")
        for sample_label, sample in (("Prompted base", base), ("SFT", sft)):
            block = re.search(
                r"^```(?:pixel)?[^\S\r\n]*\n.*?^```[^\S\r\n]*$",
                sample["text"],
                re.MULTILINE | re.DOTALL,
            )
            if block:
                lines += [
                    "<details>",
                    f"<summary>{sample_label} command block</summary>",
                    "",
                    block.group(0),
                    "",
                    "</details>",
                    "",
                ]
    (ROOT / "examples/README.md").write_text("\n".join(lines), encoding="utf-8")


def write_json(path: Path, data):
    path.write_text(
        json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


def main():
    icons = read_record(ROOT / "data/test.md")
    rasters = [target(icon) for icon in icons]
    samples = {}
    for model in ("base", "sft"):
        receipts = receipt_map(model)
        if receipts is None:
            raise RuntimeError(f"Missing locked {model} receipts")
        samples[model] = [receipts[(icon["id"], 0.0)]["samples"][0] for icon in icons]
    for method, merge in RECTANGLE_METHODS.items():
        samples[method] = [
            rectangle_sample(icon, raster, merge)
            for icon, raster in zip(icons, rasters)
        ]
    rows = [
        per_icon(icon, raster, model, sample)
        for model in MODELS
        for icon, raster, sample in zip(icons, rasters, samples[model])
    ]
    summary = {
        "methods": {},
        "paired_commands": {},
        "sft_vs_rectangle_commands": sft_command_comparison(icons, samples),
        "rectangle_overlap_reductions": sum(
            other["F"] == 1.0 and original["F"] == 1.0 and other["L"] < original["L"]
            for original, other in zip(
                samples["rectangles"], samples["overlapping_rectangles"]
            )
        ),
        "degenerate_controls": control_scores(icons, rasters),
    }
    for stratum in ("all", *STRATA):
        indices = [
            i
            for i, icon in enumerate(icons)
            if stratum == "all" or icon["stratum"] == stratum
        ]
        subset = {model: [samples[model][i] for i in indices] for model in MODELS}
        summary["methods"][stratum] = {
            model: {
                **measures(subset[model]),
                **diagnostics(
                    [
                        row
                        for row in rows
                        if row["method"] == model
                        and (stratum == "all" or row["stratum"] == stratum)
                    ]
                ),
            }
            for model in MODELS
        }
        summary["paired_commands"][stratum] = {}
        for left, right in (("base", "sft"), ("rectangles", "sft")):
            paired = compare(subset, summary["methods"][stratum], left, right)
            summary["paired_commands"][stratum][f"{right}_vs_{left}"] = {
                "joint_faithful_n": paired["joint_faithful_n"],
                "joint_command_ratio": paired["joint_command_ratio"],
            }

    output = ROOT / "results"
    output.mkdir(exist_ok=True)
    with (output / "locked-icons.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    for method, filename in (
        ("rectangles", "rectangle-programs.json"),
        ("overlapping_rectangles", "overlapping-rectangle-programs.json"),
    ):
        write_json(
            output / filename,
            [
                {"icon_id": icon["id"], **sample}
                for icon, sample in zip(icons, samples[method])
            ],
        )
    write_json(output / "submission-summary.json", summary)
    submission_chart(summary["methods"]["all"], rows)
    save_examples(icons, samples)
    print(
        "Wrote the locked rectangle comparison, metrics, figure, and 16 saved rollouts."
    )


if __name__ == "__main__":
    main()

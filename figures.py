# Purpose: render public benchmark figures directly from saved deterministic outputs.
# Scope: offline matplotlib plots; no launch tooling, inference, or training.
import statistics

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import numpy as np

from artifacts import ROOT, read_record, write_record
from results import receipt_map

BG, PANEL, TEXT, MUTED = "#0b111b", "#131e2b", "#f2f6fa", "#a3b5c5"
COLORS = {"base": "#e58c81", "sft": "#35d6df"}
STRATA = ("instances", "palettes_positions", "families", "all")
LABELS = ("New\ninstances", "New palettes\n& positions", "Held-out\nfamilies", "Pooled")


def setup():
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 20,
            "font.weight": "medium",
            "figure.facecolor": BG,
            "axes.facecolor": PANEL,
            "text.color": TEXT,
            "axes.labelcolor": MUTED,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
        }
    )


def finish(fig, filename):
    fig.text(
        0.5,
        0.035,
        "Inkling 2 Small · Tinker · pilot, single run",
        ha="center",
        color=MUTED,
        fontsize=20,
    )
    fig.savefig(ROOT / "figures" / filename, dpi=100)
    plt.close(fig)


def benchmark(stats):
    fig = plt.figure(figsize=(16, 9), dpi=100)
    fig.text(0.05, 0.925, "Finish and faithful share", fontsize=38, weight="bold")
    fig.text(
        0.05,
        0.87,
        "95% bootstrap CIs · faithful = ≥95% pixels match",
        fontsize=21,
        color=MUTED,
    )
    for row, (key, title) in enumerate(
        (("finish_rate", "Finish rate"), ("faithful_share", "Faithful share"))
    ):
        ax = fig.add_axes((0.09, 0.56 if row == 0 else 0.18, 0.85, 0.26))
        for index, model in enumerate(("base", "sft")):
            entries = [stats["models"][model][s] for s in STRATA]
            values = np.array([r["point"][key] * 100 for r in entries])
            cis = np.array([r["intervals"][key]["ci95"] for r in entries]).T * 100
            x = np.arange(4) + (-0.16 if index == 0 else 0.16)
            ax.bar(
                x,
                values,
                0.27,
                color=COLORS[model],
                label="Base" if model == "base" else "SFT",
                zorder=3,
            )
            ax.errorbar(
                x,
                values,
                (values - cis[0], cis[1] - values),
                fmt="none",
                color=TEXT,
                capsize=5,
                linewidth=2,
                zorder=4,
            )
            for px, value, high in zip(x, values, cis[1]):
                ax.text(
                    px,
                    high + 5,
                    f"{value:g}%" if value % 1 == 0 else f"{value:.1f}%",
                    color=COLORS[model],
                    ha="center",
                    fontsize=21,
                    weight="bold",
                )
        ax.set(
            ylim=(0, 128),
            yticks=(0, 50, 100),
            yticklabels=("0%", "50%", "100%"),
            xlim=(-0.55, 3.55),
        )
        ax.set_xticks(range(4), LABELS)
        ax.set_title(title, loc="left", fontsize=22, weight="bold")
        ax.tick_params(length=0, labelbottom=row == 1)
        ax.grid(axis="y", color="#283949", zorder=0)
        for spine in ax.spines.values():
            spine.set_visible(False)
        if row == 0:
            ax.legend(
                loc="upper right",
                bbox_to_anchor=(1.02, 1.51),
                ncols=2,
                frameon=False,
                labelcolor=TEXT,
            )
    finish(fig, "benchmark.png")


def tokens(icons, maps):
    fig = plt.figure(figsize=(16, 9), dpi=100)
    fig.text(0.05, 0.925, "Output tokens per icon", fontsize=38, weight="bold")
    fig.text(
        0.05,
        0.87,
        "Saved deterministic responses · reasoning + program tokens",
        fontsize=21,
        color=MUTED,
    )
    ax = fig.add_axes((0.12, 0.17, 0.80, 0.63))
    rng = np.random.default_rng(1729)
    medians = {}
    for i, model in enumerate(("base", "sft")):
        values = [
            maps[model][(r["id"], 0.0)]["samples"][0]["output_tokens"] for r in icons
        ]
        medians[model] = statistics.median(values)
        ax.scatter(
            i + rng.uniform(-0.17, 0.17, len(values)),
            values,
            s=85,
            color=COLORS[model],
            alpha=0.75,
            edgecolors=BG,
            linewidths=0.5,
            zorder=3,
        )
        median = medians[model]
        ax.plot([i - 0.21, i + 0.21], [median, median], color=TEXT, linewidth=3)
        ax.text(
            i + 0.23,
            median * (0.68 if model == "base" else 1.15),
            f"median {median:,.0f}",
            fontsize=23,
            color=COLORS[model],
        )
    ax.axhline(4096, color=COLORS["base"], linestyle="--", linewidth=2)
    ax.text(0.5, 4750, "4,096 cap", color=COLORS["base"], fontsize=22)
    ax.set(
        yscale="log",
        ylim=(30, 7000),
        xlim=(-0.5, 1.8),
        yticks=(50, 100, 500, 1000, 4096),
        yticklabels=("50", "100", "500", "1,000", "4,096"),
    )
    ax.set_xticks((0, 1), ("Base", "SFT"), fontsize=24)
    ax.set_ylabel("Output tokens · log scale", fontsize=22)
    ax.grid(axis="y", color="#283949")
    for spine in ax.spines.values():
        spine.set_visible(False)
    finish(fig, "tokens.png")
    return medians


def submission_chart(metrics, rows):
    models = ("base", "sft", "rectangles", "overlapping_rectangles")
    labels = ("Prompted base", "SFT", "Run merge", "Overlap merge")
    colours = ("#7556ae", "#007b72", "#b5671d", "#3766ab")
    measures = ("finish_rate", "faithful_share", "exact_matches")
    rate_positions = np.arange(len(measures))
    command_positions = np.arange(len(models))
    fig, (rates, commands) = plt.subplots(1, 2, figsize=(11, 4.6), layout="constrained")
    fig.suptitle(
        f"Pixel Miser on {metrics['base']['n']} locked icons",
        fontsize=16,
        weight="bold",
    )

    for index, (model, label, colour) in enumerate(zip(models, labels, colours)):
        values = [metrics[model][key] for key in measures]
        values[-1] /= metrics[model]["n"]
        rates.bar(
            rate_positions + (index - 1.5) * 0.2,
            np.array(values) * 100,
            0.18,
            label=label,
            color=colour,
        )
    rates.set(
        title="All locked icons",
        ylabel="Share of icons (%)",
        xticks=rate_positions,
        xticklabels=("Finish", "At least 95%\npixel match", "Exact\npixel match"),
        ylim=(0, 105),
    )
    rates.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.18),
        ncols=4,
        frameon=False,
        fontsize=8,
    )

    by_model = {
        model: {
            row["icon_id"]: row["commands"]
            for row in rows
            if row["method"] == model and row["faithful"]
        }
        for model in models
    }
    shared = sorted(set.intersection(*(set(data) for data in by_model.values())))
    rng = np.random.default_rng(1729)
    offsets = rng.uniform(-0.18, 0.18, len(shared))
    for position, model, colour in zip(command_positions, models, colours):
        counts = [by_model[model][icon] for icon in shared]
        commands.scatter(
            position + offsets, counts, color=colour, alpha=0.76, s=23, linewidths=0
        )
        if counts:
            commands.hlines(
                statistics.median(counts),
                position - 0.24,
                position + 0.24,
                color="#20252a",
                linewidth=2,
            )
    commands.set(
        title=f"Faithful under every method (n={len(shared)})",
        ylabel="Drawing commands",
        xticks=command_positions,
        xticklabels=("Prompted\nbase", "SFT", "Run\nmerge", "Overlap\nmerge"),
        xlim=(-0.45, len(models) - 0.55),
        ylim=(0, None),
    )
    commands.yaxis.set_major_locator(MaxNLocator(integer=True))
    for ax in (rates, commands):
        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.25)
        ax.spines[["right", "top"]].set_visible(False)
    fig.savefig(ROOT / "figures/rectangle-baseline.png", dpi=170)
    plt.close(fig)


def main():
    setup()
    stats = read_record(ROOT / "evidence/final-statistics.md")
    icons = read_record(ROOT / "data/test.md")
    maps = {model: receipt_map(model) for model in ("base", "sft")}
    benchmark(stats)
    medians = tokens(icons, maps)
    write_record(
        ROOT / "evidence/figures.md",
        {
            "median_output_tokens": medians,
            "icons": len(icons),
            "bootstrap_resamples": stats["bootstrap_resamples"],
            "benchmark_source": "evidence/final-statistics.md",
            "selection": "All deterministic locked icons; no example filtering.",
        },
        "Register the public benchmark figures and their complete-data token medians.",
    )
    print("Wrote figures/benchmark.png and figures/tokens.png.")


if __name__ == "__main__":
    main()

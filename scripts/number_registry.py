# Purpose: register public pilot measurements with their source and offline command.
# Scope: scientific settings, saved outputs, estimates, and honest null results only.
import argparse
import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def leaves(value, prefix=""):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from leaves(child, f"{prefix}.{key}" if prefix else key)
    elif isinstance(value, list):
        for i, child in enumerate(value):
            yield from leaves(child, f"{prefix}[{i}]")
    else:
        yield prefix, value


def record(path):
    return json.loads(path.read_text().split("```json\n", 1)[1].split("\n```", 1)[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = []

    def register(name, value, kind, source, command):
        if isinstance(value, (int, float)) or value is None:
            shown = f"{value:.10g}" if isinstance(value, float) else json.dumps(value)
            rows.append(f"| `{name}` | {shown} | {kind} | `{source}` | `{command}` |")

    for filename in ("experiment.toml", "failure_policy.toml"):
        for key, value in leaves(tomllib.loads((ROOT / filename).read_text())):
            register(
                filename + ":" + key,
                value,
                "design / accounting policy",
                filename,
                "python scripts/number_registry.py",
            )
    sources = {
        "final-statistics.md": "python -m results",
        "base-summary.md": "python -m baseline report --model base",
        "sft-summary.md": "python -m baseline report --model sft",
        "rs-round.md": "python -m posttrain report",
        "sampling-diversity.md": "python -m sampling_audit",
        "demo-summary.md": "python -m export_demo",
        "demo-browser.md": "python -m verify_demo",
        "data-regeneration.md": "python -m regenerate_data",
        "verification.md": "python -m verify",
        "figures.md": "python -m figures",
        "phase1-complete.md": "python -m baseline report --model base",
        "phase2-complete.md": "python -m baseline report --model sft",
        "phase3-complete.md": "python -m posttrain report",
        "sft-preflight.md": "python -m sft preflight",
    }
    for filename, command in sources.items():
        path = ROOT / "evidence" / filename
        if path.exists():
            for key, value in leaves(record(path)):
                kind = (
                    "null / unmeasured"
                    if value is None
                    else (
                        "priced design bound"
                        if filename.endswith("preflight.md")
                        else "saved measurement / offline analysis"
                    )
                )
                register(
                    filename + ":" + key, value, kind, "evidence/" + filename, command
                )
    ledger = record(ROOT / "evidence/ledger.md")
    totals = {
        "raw_usd": sum(r["raw_usd"] or 0 for r in ledger),
        "charged_usd": sum(r["charged_usd"] for r in ledger),
        "reserved_usd": sum(
            r["reservation_usd"] for r in ledger if r["status"] == "reserved"
        ),
    }
    for key, value in totals.items():
        register(
            "ledger." + key,
            value,
            "usage-based estimate",
            "evidence/ledger.md",
            "python -m pilot status",
        )
    body = (
        "<!-- Purpose: register numerical claims with their source and reproduction command. -->\n<!-- Scope: thresholds and estimates are distinct from observed model results. -->\n# Pixel Miser numbers\n\nGenerated offline with `python scripts/number_registry.py`; verify with `--check`. Raw costs sum received usage; failures retain conservative charges without fabricated usage. Saved run summaries describe the completed experiment; rerunning paid collection is not required to reproduce the analysis.\n\n| Claim | Value | Status | Source file | Command |\n| --- | ---: | --- | --- | --- |\n"
        + "\n".join(rows)
        + "\n"
    )
    path = ROOT / "NUMBERS.md"
    if args.check:
        if path.read_text() != body:
            raise SystemExit("NUMBERS.md is stale; regenerate it offline.")
        print("NUMBERS.md matches its sources.")
    else:
        path.write_text(body)
        print("Wrote NUMBERS.md.")


if __name__ == "__main__":
    main()

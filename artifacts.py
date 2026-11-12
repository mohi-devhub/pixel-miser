# Purpose: read and write structured experiment evidence without mixing it with model code.
# Scope: Markdown JSON records, atomic updates, and an append-only decision log.
import json
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def now():
    return datetime.now(UTC).isoformat()


def read_record(path):
    text = Path(path).read_text()
    return json.loads(text.split("```json\n", 1)[1].split("\n```", 1)[0])


def write_record(path, value, purpose):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = (
        f"<!-- Purpose: {purpose} -->\n"
        "<!-- Scope: machine-readable evidence; null means unmeasured. -->\n"
        "```json\n" + json.dumps(value, indent=2, allow_nan=False) + "\n```\n"
    )
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(body)
    temporary.replace(path)


def decision(phase, chosen, reason, evidence, result):
    path = ROOT / ".private/decisions.tsv"
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        path.write_text(
            "# Purpose: preserve decisions and evidence for this pilot.\n"
            "# Scope: append-only records, including stops and unresolved work.\n"
            "ts\tphase\tdecision\twhy\tevidence\tresult\n"
        )
    cells = [now(), phase, chosen, reason, evidence, result]
    cells = [str(c).replace("\t", " ").replace("\n", " ") for c in cells]
    cells = [("'" + c) if c.startswith(("=", "+", "-", "@")) else c for c in cells]
    with path.open("a") as stream:
        stream.write("\t".join(cells) + "\n")

# Purpose: reserve every paid operation and reconcile its own SDK token usage.
# Scope: phase and pilot caps include the margin; unresolved calls block new spend.
import tomllib
from decimal import Decimal
from functools import wraps
from threading import RLock

from artifacts import ROOT, now, read_record, write_record

CFG = tomllib.loads((ROOT / "experiment.toml").read_text())
LEDGER = ROOT / "evidence/ledger.md"
_LOCK = RLock()
_ACTIVE = set()
_BLOCKED = False
FAILURE_POLICY = tomllib.loads((ROOT / "failure_policy.toml").read_text())


def transaction(fn):
    @wraps(fn)
    def locked(*args, **kwargs):
        with _LOCK:
            return fn(*args, **kwargs)

    return locked


def block_new_spend():
    global _BLOCKED
    with _LOCK:
        _BLOCKED = True


class StopGate(RuntimeError):
    pass


def cost(usage, margin=True):
    rates = CFG["prices"]
    total = sum(
        Decimal(str(rates[k])) * Decimal(usage.get(k, 0))
        for k in ("prefill", "cached_prefill", "sample", "train")
    )
    return (
        total
        / Decimal(1000000)
        * ((1 + Decimal(str(CFG["budget"]["margin"]))) if margin else Decimal(1))
    )


@transaction
def entries():
    return read_record(LEDGER) if LEDGER.exists() else []


def totals(rows=None):
    rows = entries() if rows is None else rows
    return {
        "charged_usd": sum(
            r["charged_usd"]
            for r in rows
            if r["status"] in ("completed", "rejected_charged", "failed_charged")
        ),
        "reserved_usd": sum(
            r["reservation_usd"] for r in rows if r["status"] == "reserved"
        ),
        "raw_usd": sum(r["raw_usd"] for r in rows if r["status"] == "completed"),
    }


def save(rows):
    write_record(LEDGER, rows, "Keep each paid reservation and reconciled SDK usage.")
    path = ROOT / "COSTS.md"
    before, after = path.read_text().split("## Ledger\n", 1)
    _, storage = after.split("## Storage ledger", 1)
    table = "\n| Phase | Estimated raw USD | Estimated USD incl. margin |\n| --- | ---: | ---: |\n"
    for phase in sorted({r["phase"] for r in rows}):
        total = totals([r for r in rows if r["phase"] == phase])
        table += f"| {phase} | {total['raw_usd']:.8f} | {total['charged_usd']:.8f} |\n"
    total = totals(rows)
    table += f"\nTotal estimated spend including the margin and conservative failure charges: **${total['charged_usd']:.8f}**. Pending reservations: **${total['reserved_usd']:.8f}**. Source: `evidence/ledger.md`.\n\n"
    path.write_text(before + "## Ledger\n" + table + "## Storage ledger" + storage)


@transaction
def reserve(phase, label, usage, protected_usd=0, retry_of=None):
    rows = entries()
    failure_gate(phase, rows)
    if retry_of:
        parent = next(r for r in rows if r["id"] == retry_of)
        if (
            parent["status"] not in ("failed_charged", "rejected_charged")
            or parent.get("retry_of")
            or any(r.get("retry_of") == retry_of for r in rows)
        ):
            raise StopGate(
                "each failed logical request permits only one newly reserved retry"
            )
    if _BLOCKED or any(
        r["status"] == "reserved" and r["id"] not in _ACTIVE for r in rows
    ):
        raise StopGate("an earlier paid request has unresolved usage")
    amount = cost(usage)
    phase_limit = Decimal(str(CFG["budget"][f"{phase}_usd"]))
    prior = sum(
        Decimal(
            str(r["reservation_usd"] if r["status"] == "reserved" else r["charged_usd"])
        )
        for r in rows
    )
    phase_prior = sum(
        Decimal(
            str(r["reservation_usd"] if r["status"] == "reserved" else r["charged_usd"])
        )
        for r in rows
        if r["phase"] == phase
    )
    protection = Decimal(str(protected_usd))
    if (
        prior + amount + protection > Decimal(str(CFG["budget"]["cap_usd"]))
        or phase_prior + amount + protection > phase_limit
    ):
        raise StopGate(
            f"cost gate for {phase}: requested {amount} plus protected evaluation {protection}"
        )
    request = f"{phase}-{len(rows):05d}"
    rows.append(
        {
            "id": request,
            "at": now(),
            "phase": phase,
            "label": label,
            "status": "reserved",
            "reservation_usage": usage,
            "reservation_usd": float(amount),
            "protected_eval_usd": protected_usd,
            "charged_usd": 0.0,
            "raw_usd": 0.0,
            "retry_of": retry_of,
        }
    )
    save(rows)
    _ACTIVE.add(request)
    return request


def failure_stats(phase, rows=None):
    rows = entries() if rows is None else rows
    attempts = [r for r in rows if r["phase"] == phase]
    failures = sum(
        r["status"] in ("failed_charged", "rejected_charged") for r in attempts
    )
    return {
        "attempts": len(attempts),
        "failures": failures,
        "failure_share": failures / len(attempts) if attempts else 0.0,
    }


def failure_gate(phase, rows=None):
    # Historical closed resolution probes keep their original gates.
    if phase not in ("phase1", "phase2", "phase3"):
        return
    stats = failure_stats(phase, rows)
    if stats["failure_share"] > FAILURE_POLICY["stop_failure_share_above"]:
        raise StopGate(f"{phase} request failure share exceeds 5%: {stats}")


@transaction
def charge_failure(request, details, evidence):
    status = details.get("http_status")
    if not (
        details.get("transport_error") or status is not None and 400 <= status < 500
    ):
        raise StopGate("failure is neither transport nor HTTP 4xx")
    rows = entries()
    row = next(r for r in rows if r["id"] == request)
    if row["status"] == "failed_charged":
        return
    if row["status"] != "reserved":
        raise StopGate("cannot change a completed receipt")
    row.update(
        status="failed_charged",
        charged_usd=row["reservation_usd"],
        raw_usd=None,
        usage=None,
        evidence=evidence,
        failure=details,
        completed_at=now(),
        accounting_basis="full reservation charged under standing transport/4xx rule",
    )
    save(rows)
    _ACTIVE.discard(request)


@transaction
def reconcile(request, usage, evidence):
    rows = entries()
    row = next(r for r in rows if r["id"] == request)
    if row["status"] != "reserved":
        raise StopGate("request already reconciled")
    actual = cost(usage)
    row.update(
        status="completed",
        usage=usage,
        charged_usd=float(actual),
        raw_usd=float(cost(usage, margin=False)),
        evidence=evidence,
        completed_at=now(),
    )
    save(rows)
    _ACTIVE.discard(request)
    if actual > Decimal(str(row["reservation_usd"])) + Decimal("0.000000001"):
        raise StopGate("actual usage exceeded its reservation")


@transaction
def charge_rejection(request, details, evidence, historical_user_approved=False):
    """Keep the full reservation as an estimate, never invent zero billed usage."""
    status = details.get("http_status")
    if not historical_user_approved and not (
        status is not None and 400 <= status < 500 and details.get("pre_generation")
    ):
        raise StopGate("rejection is not established as pre-generation 4xx")
    rows = entries()
    row = next(r for r in rows if r["id"] == request)
    if row["status"] == "rejected_charged":
        save(rows)
        return
    if row["status"] != "reserved":
        raise StopGate("cannot change a reconciled usage receipt")
    row.update(
        status="rejected_charged",
        charged_usd=row["reservation_usd"],
        raw_usd=None,
        usage=None,
        evidence=evidence,
        rejection=details,
        accounting_basis="full reservation charged by user-approved rejection policy",
        historical_user_approved=historical_user_approved,
        completed_at=now(),
    )
    save(rows)
    _ACTIVE.discard(request)


@transaction
def check_capacity(phase, usage):
    rows = entries()
    phase_used = sum(
        Decimal(str(r["charged_usd"])) for r in rows if r["phase"] == phase
    )
    total_used = sum(Decimal(str(r["charged_usd"])) for r in rows)
    amount = cost(usage)
    if any(r["status"] == "reserved" for r in rows):
        raise StopGate("unresolved paid request")
    if phase_used + amount > Decimal(
        str(CFG["budget"][f"{phase}_usd"])
    ) or total_used + amount > Decimal(str(CFG["budget"]["cap_usd"])):
        raise StopGate(f"complete {phase} reservation does not fit")
    return float(amount)

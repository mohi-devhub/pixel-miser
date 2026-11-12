# Purpose: classify and record request failures under the user's standing retry rule.
# Scope: charge reservations without inventing usage, then enforce the phase failure gate.
import tinker

from access import error_details
from artifacts import ROOT, now, write_record
from budget import block_new_spend, charge_failure, failure_gate


def eligible(error):
    error = root_error(error)
    status = getattr(error, "status_code", None)
    return (
        isinstance(error, (tinker.APIConnectionError, TimeoutError, ConnectionError))
        or status is not None
        and 400 <= status < 500
    )


def root_error(error):
    while error.__cause__ is not None and not isinstance(
        error, (tinker.APIError, TimeoutError, ConnectionError)
    ):
        error = error.__cause__
    return error


def retain_failure(request, phase, error, context=None):
    error = root_error(error)
    details = {
        **error_details(error),
        "error_type": type(error).__name__,
        "transport_error": isinstance(
            error, (tinker.APIConnectionError, TimeoutError, ConnectionError)
        ),
    }
    path = ROOT / f"evidence/outputs/{request}.md"
    record = {
        **(context or {}),
        "request_id": request,
        "at": now(),
        "status": "usage_unresolved",
        "diagnostics": details,
        "usage": None,
        "samples": [],
    }
    if eligible(error):
        record["status"] = "failed_charged"
        write_record(
            path,
            record,
            "Retain a charged failed attempt and its redacted diagnostics.",
        )
        charge_failure(request, details, str(path.relative_to(ROOT)))
        failure_gate(phase)
        return record
    write_record(
        path, record, "Keep an unclassified failure with its blocking reservation."
    )
    block_new_spend()
    raise error

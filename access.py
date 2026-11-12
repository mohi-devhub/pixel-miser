# Purpose: verify model access using only this repository's ignored credential file.
# Scope: read-only capabilities; never create a model session or print a credential.
import tinker
from dotenv import dotenv_values

from artifacts import ROOT, now, write_record

MODEL = "thinkingmachines/Inkling-2-Small"


def api_key():
    key = dotenv_values(ROOT / ".env", interpolate=False).get("TINKER_API_KEY")
    if not key:
        raise RuntimeError("missing repository .env credential")
    return key


def error_details(error):
    key = dotenv_values(ROOT / ".env", interpolate=False).get("TINKER_API_KEY")
    message = str(getattr(error, "message", ""))
    if key:
        message = message.replace(key, "[REDACTED]")
    return {
        "http_status": getattr(error, "status_code", None),
        "request_id": getattr(error, "request_id", None),
        "message": message[:3000],
    }


def capabilities():
    record = {"checked_at": now(), "status": "blocked", "model": None}
    try:
        client = tinker.RestClient(api_key=api_key())
        response = client.get_server_capabilities().result(timeout=45)
        match = next(
            (m for m in response.supported_models if m.model_name == MODEL), None
        )
        record.update(
            status="ok" if match else "model_not_available",
            model=match.model_dump() if match else None,
        )
    except (RuntimeError, tinker.APIError, TimeoutError, ValueError) as error:
        record["error_type"] = type(error).__name__
    write_record(
        ROOT / "evidence/access.md",
        record,
        "Record the read-only model capabilities check.",
    )
    return record


if __name__ == "__main__":
    print(capabilities())

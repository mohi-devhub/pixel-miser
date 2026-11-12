# Purpose: run the development resolution comparison and frozen baseline reproducibly.
# Scope: reserve before every sample; use parsed programs and preserve all raw SDK usage.
import argparse
import hashlib
import statistics
from threading import RLock

import numpy as np
import tinker
from tinker.lib.retry_handler import RetryConfig
from tinker_cookbook.renderers import get_text_content

from access import MODEL, error_details
from artifacts import ROOT, now, read_record, write_record
from budget import (
    CFG,
    StopGate,
    block_new_spend,
    entries,
    reconcile,
    reserve,
    totals,
)
from gen import HELDOUT_FAMILIES, TRAIN_FAMILIES, generate, target
from prompting import messages, prompt, renderer
from reward import score

DATA = ROOT / "data"
_RENDER_LOCK = RLock()


def development():
    path = DATA / "development.md"
    if not path.exists():
        write_record(
            path,
            generate(
                CFG["data"]["development_icons"], TRAIN_FAMILIES, "development", 1729000
            ),
            "Keep development icons generated before resolution selection.",
        )
    return read_record(path)


def raw_samples(
    client,
    record,
    side,
    phase,
    temperature=0.0,
    count=1,
    base_length=None,
    run_id="resolution-v2",
    effort=None,
    max_tokens=None,
    permit_rejection=False,
    model_identity=MODEL,
    retry_of=None,
    protected_usd=0,
):
    effort = CFG["model"]["effort"] if effort is None else effort
    max_tokens = CFG["model"]["max_output_tokens"] if max_tokens is None else max_tokens
    template_hash = hashlib.sha256((ROOT / "prompt.md").read_bytes()).hexdigest()
    with _RENDER_LOCK:
        model_input = prompt(record, side, effort=effort)
    prompt_hash = hashlib.sha256(model_input.model_dump_json().encode()).hexdigest()
    seed = CFG["analysis"]["seed"]
    for entry in entries():
        if entry["phase"] != phase or entry["status"] not in (
            "completed",
            "rejected_charged",
        ):
            continue
        if (
            entry.get("label")
            != f"{record['id']} side={side} temperature={temperature}"
        ):
            continue
        saved = read_record(ROOT / entry["evidence"])
        sequences = saved.get("samples", saved.get("raw_sequences", []))
        if (
            saved.get("icon_id"),
            saved.get("side"),
            saved.get("temperature"),
            saved.get("count", len(sequences)),
        ) == (
            record["id"],
            side,
            temperature,
            count,
        ) and (
            saved.get("run_id"),
            saved.get("effort"),
            saved.get("max_tokens"),
            saved.get("template_sha256"),
        ) == (run_id, effort, max_tokens, template_hash):
            if (
                saved.get("prompt_sha256"),
                saved.get("seed"),
                saved.get("model_identity"),
            ) != (prompt_hash, seed, model_identity):
                raise StopGate(
                    "matching cached receipt has changed or missing request identity; do not redraw"
                )
            if saved.get("status") == "rejected_charged":
                if permit_rejection:
                    return saved
                raise StopGate("cached request was rejected")
            if "samples" not in saved:
                raise StopGate("completed receipt needs local grading; do not redraw")
            return saved
    from sampling_audit import guard_group

    guard_group(count, seed)
    encoded_text = "".join(
        renderer().tokenizer.decode(c.tokens)
        for c in model_input.chunks
        if c.type == "encoded_text"
    )
    effort_lines = [
        line.split("<|end_message|>")[0]
        for line in encoded_text.split("Thinking effort level: ")[1:]
    ]
    if len(effort_lines) != 1:
        raise StopGate("prompt must contain exactly one rendered effort directive")
    settings = {
        "run_id": run_id,
        "effort": effort,
        "max_tokens": max_tokens,
        "seed": seed,
        "model_identity": model_identity,
        "template_sha256": template_hash,
        "prompt_sha256": prompt_hash,
        "rendered_effort_directives": effort_lines,
        "count": count,
    }
    upper = {
        "prefill": model_input.length * count,
        "sample": max_tokens * count,
    }
    parameters = tinker.SamplingParams(
        max_tokens=max_tokens,
        temperature=temperature,
        stop=renderer().get_stop_sequences(),
        seed=CFG["analysis"]["seed"],
    )
    request = reserve(
        phase,
        f"{record['id']} side={side} temperature={temperature}",
        upper,
        protected_usd=protected_usd,
        retry_of=retry_of,
    )
    path = ROOT / "evidence/outputs" / f"{request}.md"
    from request_policy import Attempt, AttemptsExhausted

    context = Attempt(
        request,
        phase,
        f"{record['id']} side={side} temperature={temperature}",
        upper,
        protection=protected_usd,
        retries=int(retry_of is not None),
        metadata={
            **settings,
            "icon_id": record["id"],
            "side": side,
            "temperature": temperature,
        },
    )
    if hasattr(client, "_pixel_contexts"):
        client._pixel_contexts[id(model_input)] = context
    try:
        response = client.sample(model_input, count, parameters).result()
    except AttemptsExhausted as error:
        return error.receipt
    except (tinker.APIError, RuntimeError, TimeoutError, ConnectionError) as error:
        if isinstance(error, StopGate):
            raise
        from failure_policy import retain_failure

        return retain_failure(
            context.request,
            phase,
            error,
            {
                **settings,
                "icon_id": record["id"],
                "side": side,
                "temperature": temperature,
                "prompt_tokens": model_input.length,
                "image_tokens": [
                    c.length for c in model_input.chunks if c.type == "image"
                ],
                "retry_of": retry_of,
            },
        )
    request = context.request
    path = ROOT / "evidence/outputs" / f"{request}.md"
    # SDK describes multi-sample extra prefills as cached. Keep every returned token.
    hit = response.prompt_cache_hit_tokens
    if not 0 <= hit <= model_input.length or len(response.sequences) != count:
        block_new_spend()
        raise StopGate("inconsistent SDK sampling usage")
    usage = {
        "prefill": model_input.length - hit,
        "cached_prefill": hit + model_input.length * (count - 1),
        "sample": sum(len(s.tokens) for s in response.sequences),
        "train": 0,
    }
    receipt = {
        **settings,
        "request_id": request,
        "at": now(),
        "icon_id": record["id"],
        "side": side,
        "temperature": temperature,
        "prompt_tokens": model_input.length,
        "image_tokens": [c.length for c in model_input.chunks if c.type == "image"],
        "usage": usage,
        "raw_sequences": [
            {
                "tokens": s.tokens,
                "sequence_id": s.sequence_id,
                "stop_reason": s.stop_reason,
            }
            for s in response.sequences
        ],
    }
    write_record(
        path, receipt, "Preserve the SDK receipt before parsing any model text."
    )
    reconcile(request, usage, str(path.relative_to(ROOT)))
    samples = []
    for sequence in response.sequences:
        with _RENDER_LOCK:
            message, termination = renderer().parse_response(sequence.tokens)
        text = get_text_content(message)
        samples.append(
            {
                "text": text,
                "tokens": sequence.tokens,
                "sequence_id": sequence.sequence_id,
                "stop_reason": sequence.stop_reason,
                "termination": str(termination),
                "output_tokens": len(sequence.tokens),
                **score(text, target(record), record["L_ref"], base_length),
            }
        )
    result = {
        **settings,
        "status": "completed",
        "request_id": request,
        "at": now(),
        "icon_id": record["id"],
        "side": side,
        "temperature": temperature,
        "prompt_tokens": model_input.length,
        "image_tokens": [c.length for c in model_input.chunks if c.type == "image"],
        "usage": usage,
        "samples": samples,
    }
    write_record(path, result, "Preserve sampled tokens, parsed scores, and SDK usage.")
    return result


def summary(samples):
    return {
        "icons": len(samples),
        "mean_F": float(np.mean([s["F"] for s in samples])),
        "faithful_share": float(np.mean([s["faithful"] for s in samples])),
        "parse_rate": float(np.mean([s["parse_ok"] for s in samples])),
        "median_commands": statistics.median(
            s["L"] for s in samples if s["L"] is not None
        )
        if any(s["L"] is not None for s in samples)
        else None,
        "mean_output_tokens": float(np.mean([s["output_tokens"] for s in samples])),
    }


def new_sampler(service, model_path=None):
    client = service.create_sampling_client(
        model_path=model_path,
        base_model=None if model_path else MODEL,
        retry_config=RetryConfig(enable_retry_logic=False),
    ).result()
    # This pinned SDK has a second retry loop below RetryConfig. Suppress it on
    # this holder only, so a failed paid submission stays one logical attempt.
    client.holder.execute_with_retries = send_once
    from request_policy import install, own_future

    install(client.holder)
    client._pixel_contexts = {}
    original_send = client._send_asample_request

    async def guarded_send(*args, **kwargs):
        try:
            response = await original_send(*args, **kwargs)
        except tinker.APIStatusError as error:
            # This boundary precedes the generation future. Future/poll failures
            # are not classified as pre-generation merely because they are 4xx.
            error._pixel_miser_submission_rejection = True
            raise
        if response is None:
            raise StopGate(
                "SDK returned backpressure or a billing pause; no automatic resubmission"
            )
        sent_prompt = kwargs.get("prompt", args[2] if len(args) > 2 else None)
        context = client._pixel_contexts.get(id(sent_prompt))
        if context is not None:
            own_future(client.holder, response, context)
        return response

    client._send_asample_request = guarded_send
    return client


async def send_once(call, *args, **kwargs):
    return await call(*args, **kwargs)


def lock():
    if (DATA / "lock.md").exists():
        raise StopGate("manifests are already locked")
    chosen = CFG["dsl"]["image_side"]
    dev = development()
    geometries, images = {r["geometry_id"] for r in dev}, {r["image_hash"] for r in dev}
    training = generate(
        CFG["data"]["candidate_train_icons"],
        TRAIN_FAMILIES,
        "train",
        2729000,
        geometries,
        images,
    )
    test = []
    for stratum, families, count, seed in (
        ("instances", TRAIN_FAMILIES, CFG["data"]["test_instances"], 3729000),
        (
            "palettes_positions",
            TRAIN_FAMILIES,
            CFG["data"]["test_palettes_positions"],
            4729000,
        ),
        ("families", HELDOUT_FAMILIES, CFG["data"]["test_families"], 5729000),
    ):
        test += generate(count, families, stratum, seed, geometries, images)
    write_record(
        DATA / "train.md", training, "Keep generated reference training programs."
    )
    write_record(
        DATA / "test.md",
        test,
        "Freeze the locked evaluation icons without model outputs.",
    )
    hashes = {
        name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        for name in [
            "data/development.md",
            "data/train.md",
            "data/test.md",
            "dsl.py",
            "gen.py",
            "prompting.py",
            "prompt.md",
            "experiment.toml",
        ]
    }
    canonical_prompts = {
        r["id"]: hashlib.sha256(repr(messages(r, chosen)).encode()).hexdigest()
        for r in dev + training + test
    }
    lock_record = {
        "at": now(),
        "side": chosen,
        "file_sha256": hashes,
        "full_prompt_sha256": canonical_prompts,
        "train_count": len(training),
        "development_count": len(dev),
        "test_count": len(test),
    }
    write_record(
        DATA / "lock.md",
        lock_record,
        "Freeze chosen resolution, source files, manifests, and full prompts.",
    )
    print("Locked chosen resolution, prompts, and manifests.")


def verify_lock():
    frozen = read_record(DATA / "lock.md")
    for name, expected in frozen["file_sha256"].items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            raise StopGate(f"frozen input changed: {name}")
    return frozen


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["lock", "status"])
    args = parser.parse_args()
    if args.command == "lock":
        lock()
    else:
        print(totals())


if __name__ == "__main__":
    try:
        main()
    except (StopGate, tinker.APIError, RuntimeError) as error:
        write_record(
            ROOT / "evidence/latest-stop.md",
            {
                "at": now(),
                "error_type": type(error).__name__,
                "reason": str(error)
                if isinstance(error, StopGate)
                else "SDK or local failure; no application retry or further paid work",
                **error_details(error),
                "totals": totals(),
            },
            "Record the stop gate before further paid work.",
        )
        raise SystemExit(
            f"Stopped: {type(error).__name__}. See evidence/latest-stop.md."
        ) from None

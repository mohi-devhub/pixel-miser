# Purpose: run the frozen full baseline and identical checkpoint evaluations.
# Scope: bounded concurrent requests, immutable receipts, and paired-icon summaries.
import argparse
import hashlib
import statistics
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import tinker
from PIL import Image

from access import MODEL, api_key
from artifacts import ROOT, decision, now, read_record, write_record
from budget import (
    CFG,
    StopGate,
    block_new_spend,
    check_capacity,
    cost,
    entries,
    failure_stats,
    reconcile,
    reserve,
    totals,
)
from dsl import COLOURS, render
from gen import rgb_image
from pilot import development, lock, new_sampler, raw_samples, verify_lock
from prompting import prompt


def historical_development():
    outputs = [
        r
        for r in read_record(ROOT / "evidence/base-progress.md")
        if r.get("run_id") == "v2-paired-check"
    ]
    records = {r["id"]: r for r in development()}
    retained = []
    for output in outputs:
        if output["side"] != 256:
            continue
        actual = hashlib.sha256(
            prompt(records[output["icon_id"]], 256).model_dump_json().encode()
        ).hexdigest()
        assert output["prompt_sha256"] == actual
        assert output["max_tokens"] == 4096 and output["effort"] == 0
        assert output["temperature"] == 0 and len(output["samples"]) == 1
        retained.append(output)
    assert len(retained) == 10
    return retained


def evaluation_usage(records):
    return {
        "prefill": sum(prompt(r, 256).length * 5 for r in records),
        "sample": len(records) * 5 * 4096,
    }


def preflight():
    if not (ROOT / "data/lock.md").exists():
        lock()
    verify_lock()
    test = read_record(ROOT / "data/test.md")
    old = historical_development()
    reused = {r["icon_id"] for r in old}
    extra = [r for r in development() if r["id"] not in reused]
    usage = evaluation_usage(test)
    usage["prefill"] += sum(prompt(r, 256).length for r in extra)
    usage["sample"] += len(extra) * 4096
    priced = check_capacity("phase1", usage)
    evaluation = float(cost(evaluation_usage(test)))
    result = {
        "at": now(),
        "test_icons": len(test),
        "test_outputs": len(test) * 5,
        "development_reused": len(old),
        "development_new": len(extra),
        "image_tokens_each": 49,
        "images_per_prompt": 2,
        "output_cap": 4096,
        "reservation_usage": usage,
        "phase1_maximum_additional_usd": priced,
        "locked_evaluation_maximum_usd": evaluation,
        "phase2_training_available_usd": CFG["budget"]["phase2_usd"] - evaluation,
        "phase3_cap_usd": CFG["budget"]["phase3_usd"],
    }
    write_record(
        ROOT / "evidence/baseline-preflight.md",
        result,
        "Price the complete baseline before its first request.",
    )
    return result


def run(name="base", checkpoint=None):
    verify_lock()
    test = read_record(ROOT / "data/test.md")
    dev = development()
    phase = {"base": "phase1", "sft": "phase2", "rl": "phase3"}[name]
    existing_path = ROOT / f"evidence/{name}-progress.md"
    outputs = read_record(existing_path) if existing_path.exists() else []
    if name == "base" and not outputs:
        outputs = historical_development()
    done = {(o["icon_id"], o["temperature"]) for o in outputs}
    jobs = [
        (r, temperature, count)
        for r in test
        for temperature, count in [(0.0, 1), (0.8, 4)]
    ]
    if name == "base":
        jobs += [(r, 0.0, 1) for r in dev]
    jobs = [j for j in jobs if (j[0]["id"], j[1]) not in done]
    if any(n > 1 for _, _, n in jobs):
        from sampling_audit import guard_group

        guard_group(max(n for _, _, n in jobs), CFG["analysis"]["seed"])
    usage = {
        "prefill": sum(prompt(r, 256).length * n for r, _, n in jobs),
        "sample": sum(n * 4096 for _, _, n in jobs),
    }
    maximum = check_capacity(phase, usage)
    write_record(
        ROOT / f"evidence/{name}-resume-preflight.md",
        {
            "at": now(),
            "missing_responses": sum(n for _, _, n in jobs),
            "missing_test_responses": sum(
                n for r, _, n in jobs if r["stratum"] != "development"
            ),
            "additional_development_responses": sum(
                n for r, _, n in jobs if r["stratum"] == "development"
            ),
            "reservation_usage": usage,
            "maximum_additional_usd": maximum,
            "failure_stats": failure_stats(phase),
        },
        "Reprice only missing draws, retaining all completed baseline receipts.",
    )
    client = setup_sampler(name, phase, checkpoint) if jobs else None
    first_error = None
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {
            pool.submit(
                sample_with_retry,
                client,
                r,
                256,
                phase,
                temperature=t,
                count=n,
                run_id=f"{name}-locked-v3",
                model_identity=checkpoint or MODEL,
                permit_rejection=True,
            ): (r["id"], t)
            for r, t, n in jobs
        }
        for future in as_completed(futures):
            if future.cancelled():
                continue
            try:
                output = future.result()
                outputs.append(output)
                outputs.sort(key=lambda o: (o["icon_id"], o["temperature"]))
                write_record(
                    existing_path,
                    outputs,
                    "Keep every locked evaluation request and development calibration draw.",
                )
                print(
                    f"{name}: {len(outputs)} requests saved; charged ${totals()['charged_usd']:.6f}",
                    flush=True,
                )
            except Exception as error:  # noqa: BLE001 — drain every reserved request before raising.
                block_new_spend()
                first_error = first_error or error
                for pending in futures:
                    pending.cancel()
    if first_error:
        raise first_error
    report(name)
    if name == "base":
        calibration = {}
        for family in CFG["data"]["train_families"]:
            samples = [
                o["samples"][0]
                for o in outputs
                if o["icon_id"] in {r["id"] for r in dev if r["family"] == family}
            ]
            lengths = [s["L"] for s in samples if s["parse_ok"] and s["L"]]
            calibration[family] = {
                "n": len(samples),
                "T_base": statistics.median(s["output_tokens"] for s in samples),
                "L_base": statistics.median(lengths) if lengths else None,
            }
        write_record(
            ROOT / "evidence/calibration.md",
            calibration,
            "Freeze reward denominators using development base outputs only.",
        )
    decision(
        phase,
        f"Completed {name} locked evaluation",
        "Same manifests and sampling settings for every model",
        f"evidence/{name}-summary.md",
        "complete",
    )


def sample_with_retry(client, record, side, phase, **kwargs):
    label = f"{record['id']} side={side} temperature={kwargs.get('temperature', 0.0)}"
    failed = [
        r
        for r in entries()
        if r["phase"] == phase
        and r["label"] == label
        and r["status"] == "failed_charged"
    ]
    parent = failed[-1]["id"] if failed else None
    attempts_left = 1 if parent else 2
    for _ in range(attempts_left):
        output = raw_samples(client, record, side, phase, retry_of=parent, **kwargs)
        if output["status"] == "completed":
            return output
        parent = output["request_id"]
        if output.get("retry_exhausted"):
            break
    # Exhausted logical requests remain quality failures; token usage stays null.
    from gen import target
    from reward import score

    count = kwargs.get("count", 1)
    sample = {
        **score("", target(record), record["L_ref"]),
        "text": "",
        "tokens": [],
        "sequence_id": None,
        "stop_reason": "request_failure",
        "output_tokens": None,
    }
    return {
        **output,
        "status": "failed_terminal",
        "samples": [dict(sample) for _ in range(count)],
    }


def setup_sampler(name, phase, checkpoint=None):
    from failure_policy import retain_failure

    label = f"sampling client setup {name}"
    failures = [
        r
        for r in entries()
        if r["phase"] == phase
        and r["label"] == label
        and r["status"] == "failed_charged"
    ]
    parent = failures[-1]["id"] if failures else None
    for attempt in range(1 if parent else 2):
        request = reserve(phase, label, {}, retry_of=parent)
        try:
            service = tinker.ServiceClient(api_key=api_key())
            client = new_sampler(service, checkpoint)
        except (
            tinker.APIError,
            RuntimeError,
            TimeoutError,
            ConnectionError,
            ValueError,
        ) as error:
            retain_failure(
                request,
                phase,
                error,
                {
                    "operation": "sampling client setup",
                    "model_identity": checkpoint or MODEL,
                },
            )
            parent = request
            if failures or attempt:
                raise
        else:
            path = ROOT / f"evidence/outputs/{request}.md"
            write_record(
                path,
                {
                    "request_id": request,
                    "operation": label,
                    "model_identity": checkpoint or MODEL,
                    "usage": {},
                    "basis": "zero-token session setup; no sample request",
                },
                "Retain the successful zero-token sampling setup attempt.",
            )
            reconcile(request, {}, str(path.relative_to(ROOT)))
            return client


def measures(samples):
    lengths = [s["L"] for s in samples if s["L"] is not None]
    ratios = [s["L_over_ref"] for s in samples if s["L_over_ref"] is not None]
    finished = [s for s in samples if s["parse_ok"] and s["stop_reason"] != "length"]
    return {
        "n": len(samples),
        "mean_F": float(np.mean([s["F"] for s in samples])),
        "faithful_share": float(np.mean([s["faithful"] for s in samples])),
        "parse_rate": float(np.mean([s["parse_ok"] for s in samples])),
        "finish_rate": len(finished) / len(samples),
        "truncation_rate": float(
            np.mean([s["stop_reason"] == "length" for s in samples])
        ),
        "conditional_mean_F": float(np.mean([s["F"] for s in finished]))
        if finished
        else None,
        "median_commands": statistics.median(lengths) if lengths else None,
        "median_L_over_ref": statistics.median(ratios) if ratios else None,
        "mean_output_tokens": float(np.mean([s["output_tokens"] for s in samples]))
        if all(s["output_tokens"] is not None for s in samples)
        else None,
    }


def no_room_gate():
    from tinker_cookbook.renderers import TrainOnWhat

    from prompting import messages, renderer

    test = read_record(ROOT / "data/test.md")
    outputs = read_record(ROOT / "evidence/base-progress.md")
    lookup = {
        r["icon_id"]: r["samples"][0]
        for r in outputs
        if r["temperature"] == 0 and r.get("status") in ("completed", "failed_terminal")
    }
    samples = [lookup[r["id"]] for r in test]
    counts = []
    for r in test:
        _, weights = renderer().build_supervised_example(
            messages(r, 256) + [{"role": "assistant", "content": r["reference"]}],
            train_on_what=TrainOnWhat.LAST_ASSISTANT_MESSAGE,
            effort=0.0,
        )
        counts.append(int(sum(weights)))
    compact = sum(
        s["parse_ok"]
        and s["stop_reason"] != "length"
        and s["faithful"]
        and s["output_tokens"] <= 1.20 * n
        for s, n in zip(samples, counts)
    ) / len(samples)
    metrics = measures(samples)
    stop = (
        metrics["finish_rate"] >= 0.95
        and metrics["faithful_share"] >= 0.95
        and compact >= 0.95
    )
    record = {
        "at": now(),
        "threshold_share": 0.95,
        "reference_token_ratio_threshold": 1.20,
        "finish_rate": metrics["finish_rate"],
        "faithful_share": metrics["faithful_share"],
        "faithful_finished_near_reference_token_share": compact,
        "no_room_stop": stop,
    }
    write_record(
        ROOT / "evidence/base-gates.md",
        record,
        "Apply the amended endpoint-compatible no-room gate before training.",
    )
    if stop:
        raise StopGate(
            "base meets amended near-ceiling finish, fidelity, and token criteria"
        )
    return record


def report(name):
    outputs = read_record(ROOT / f"evidence/{name}-progress.md")
    test = read_record(ROOT / "data/test.md")
    lookup = {(o["icon_id"], o["temperature"]): o for o in outputs}
    if any(
        lookup.get((r["id"], t), {}).get("status")
        not in ("completed", "failed_terminal")
        for r in test
        for t in (0.0, 0.8)
    ):
        raise StopGate(
            "evaluation contains a rejected or missing request; preserve null usage"
        )
    groups = {
        "all": test,
        **{
            s: [r for r in test if r["stratum"] == s]
            for s in ("instances", "palettes_positions", "families")
        },
    }
    result = {}
    for stratum, records in groups.items():
        samples = [lookup[(r["id"], 0.0)]["samples"][0] for r in records]
        stochastic = [measures(lookup[(r["id"], 0.8)]["samples"]) for r in records]
        result[stratum] = {
            "deterministic": measures(samples),
            "independent_four_candidate_diagnostic_valid": False
            if (ROOT / "evidence/sampling-diversity.md").exists()
            else None,
            "stochastic_note": "Four returns shared a seed and were token-identical; intended independent search is invalid. See sampling-diversity.md."
            if (ROOT / "evidence/sampling-diversity.md").exists()
            else None,
            "stochastic_icon_means": {
                k: float(np.mean([s[k] for s in stochastic]))
                if all(s[k] is not None for s in stochastic)
                else None
                for k in (
                    "mean_F",
                    "faithful_share",
                    "parse_rate",
                    "finish_rate",
                    "truncation_rate",
                    "mean_output_tokens",
                )
            },
            "oracle_best_of_four_F": float(
                np.mean(
                    [
                        max(s["F"] for s in lookup[(r["id"], 0.8)]["samples"])
                        for r in records
                    ]
                )
            ),
        }
    write_record(
        ROOT / f"evidence/{name}-summary.md",
        result,
        "Summarize all locked icons without dropping failed programs.",
    )
    for r in test[:10]:
        sample = lookup[(r["id"], 0.0)]["samples"][0]
        predicted = np.array([r["palette"][c] for c in COLOURS], dtype=np.uint8)[
            render(sample["text"])
        ]
        combined = Image.new("RGB", (512, 256))
        combined.paste(
            Image.fromarray(rgb_image(r)).resize((256, 256), Image.Resampling.NEAREST),
            (0, 0),
        )
        combined.paste(
            Image.fromarray(predicted).resize((256, 256), Image.Resampling.NEAREST),
            (256, 0),
        )
        path = ROOT / f"examples/{name}/{r['id']}.png"
        path.parent.mkdir(parents=True, exist_ok=True)
        combined.save(path)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["preflight", "run", "report"])
    parser.add_argument("--model", default="base", choices=["base", "sft", "rl"])
    parser.add_argument("--checkpoint")
    args = parser.parse_args()
    if args.command == "preflight":
        print(preflight())
    elif args.command == "report":
        print(report(args.model))
    else:
        run(args.model, args.checkpoint)

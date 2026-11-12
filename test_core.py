# Purpose: verify drawing semantics, scoring incentives, and data leakage boundaries.
# Scope: local behavioural tests; no credentials, model calls, or training.
import unittest

import numpy as np

from dsl import COLOURS, parse, render
from gen import HELDOUT_FAMILIES, TRAIN_FAMILIES, generate, target
from reward import score


def code(body):
    return "```pixel\n" + body + "\n```"


class DrawingTests(unittest.TestCase):
    def test_rect_and_overwrite(self):
        image = render(code("rect 2 3 4 5 red\npx 2 3 blue"))
        self.assertEqual(np.sum(image != 0), 20)
        self.assertEqual(image[3, 2], COLOURS.index("blue"))
        self.assertEqual(image[7, 5], COLOURS.index("red"))
        self.assertEqual(image[8, 5], 0)

    def test_lines_and_circle(self):
        image = render(
            code("line 0 0 3 3 red\nline 5 8 5 5 blue\ncircle 20 20 1 green")
        )
        self.assertTrue(all(image[i, i] == COLOURS.index("red") for i in range(4)))
        self.assertEqual(np.sum(image == COLOURS.index("blue")), 4)
        self.assertEqual(np.sum(image == COLOURS.index("green")), 5)
        self.assertEqual(render(code("circle 0 0 0 red"))[0, 0], COLOURS.index("red"))

    def test_malformed_and_fences(self):
        for text in (
            "rect 0 0 3 3 red",
            "```pixel\npx 0 0 red",
            code("import os"),
            code("px 1.5 0 red"),
            code("px 1 0 cyan"),
            code("rect 0 0 -1 2 red"),
            code("px 0 0 red") + "\n" + code("px 1 1 red"),
        ):
            self.assertFalse(parse(text).parse_ok, text)
        self.assertTrue(
            parse("explanation\n" + code("px 0 0 red") + "\nignored").parse_ok
        )
        self.assertTrue(parse(code("")).parse_ok)
        self.assertFalse(parse("```pixel\npx 0 0 red\n````").parse_ok)
        self.assertFalse(parse("````pixel\npx 0 0 red\n```").parse_ok)
        self.assertEqual(parse(code("bad\nbad")).invalid_fraction, 1.0)

    def test_clipping_and_cap(self):
        program = parse(code("rect -2 30 50 6 red"))
        self.assertEqual(program.invalid_lines, 1)
        self.assertEqual(np.sum(render(program) != 0), 64)
        self.assertTrue(parse(code("\n".join(["px 0 0 red"] * 256))).parse_ok)
        self.assertFalse(parse(code("\n".join(["px 0 0 red"] * 257))).parse_ok)
        good = code("\n".join(["px 0 0 red"] * 9 + ["px -1 0 red"]))
        self.assertEqual(score(good, render(good), 1, 10)["F"], 1)
        bad = code("\n".join(["px 0 0 red"] * 8 + ["px -1 0 red"]))
        self.assertEqual(score(bad, render(bad), 1, 10)["F"], 0)

    def test_reward(self):
        reference = code("rect 4 4 15 15 red")
        expected = render(reference)
        perfect = score(reference, expected, 1, 20)
        self.assertEqual(perfect["F"], 1)
        self.assertGreater(perfect["reward"], 1)
        pixel_dump = code(
            "\n".join(f"px {x} {y} red" for y in range(4, 19) for x in range(4, 19))
        )
        self.assertEqual(score(pixel_dump, expected, 1, 20)["reward"], 1)
        empty = score(code(""), expected, 1, 20)
        self.assertLess(empty["F"], 0.95)
        self.assertEqual(empty["reward"], empty["F"])
        wrong = score(code("rect 0 0 3 3 blue"), expected, 1, 20)
        self.assertLess(wrong["reward"], 0.95)
        self.assertEqual(score("unparseable", expected, 1, 20)["reward"], 0)
        self.assertEqual(score(reference, expected, 1)["reward"], 1)
        self.assertIsNone(perfect["colour_iou"]["purple"])
        self.assertFalse(
            parse(
                code("\n".join(f"px {x} {y} red" for x in range(32) for y in range(32)))
            ).parse_ok
        )

    def test_generated_families_and_splits(self):
        geometries, images = set(), set()
        fitting = generate(24, TRAIN_FAMILIES, "train", 1000, geometries, images)
        heldout = generate(8, HELDOUT_FAMILIES, "families", 2000, geometries, images)
        shifted = generate(
            12, TRAIN_FAMILIES, "palettes_positions", 3000, geometries, images
        )
        self.assertEqual(len(geometries), 44)
        self.assertFalse(
            {r["palette_id"] for r in fitting} & {r["palette_id"] for r in shifted}
        )
        for record in fitting + heldout + shifted:
            self.assertEqual(
                score(record["reference"], target(record), record["L_ref"])["F"], 1
            )
            self.assertGreaterEqual(np.mean(target(record) != 0), 0.20)
            self.assertEqual(parse(record["reference"]).invalid_lines, 0)
        self.assertEqual(fitting, generate(24, TRAIN_FAMILIES, "train", 1000))

    def test_geometry_after_pruning(self):
        from gen import geometry_id, icon

        a = icon("fish", 2729580, "train")
        b = icon("fish", 4729006, "palettes_positions")
        self.assertEqual(
            geometry_id(a["reference"], a["position"]),
            geometry_id(b["reference"], b["position"]),
        )
        self.assertEqual(a["geometry_id"], b["geometry_id"])


class BudgetTests(unittest.TestCase):
    def test_only_submission_error_is_marked_pre_generation(self):
        import asyncio
        from types import SimpleNamespace
        from unittest.mock import AsyncMock, Mock

        import httpx
        import tinker

        import pilot

        error = tinker.BadRequestError(
            "validation fixture",
            response=httpx.Response(
                400, request=httpx.Request("POST", "https://example.invalid")
            ),
            body={"detail": "validation fixture"},
        )
        sender = AsyncMock(side_effect=error)
        client = SimpleNamespace(
            holder=SimpleNamespace(execute_with_retries=None, aclient=Mock()),
            _send_asample_request=sender,
        )
        service = Mock()
        service.create_sampling_client.return_value.result.return_value = client
        pilot.new_sampler(service)
        self.assertFalse(getattr(error, "_pixel_miser_submission_rejection", False))
        with self.assertRaises(tinker.BadRequestError):
            asyncio.run(client._send_asample_request())
        self.assertTrue(error._pixel_miser_submission_rejection)
        self.assertEqual(sender.await_count, 1)

    def test_pre_generation_rejection_keeps_charge_and_allows_next_request(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch

        import budget

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "COSTS.md").write_text("## Ledger\n\n## Storage ledger\n")
            with (
                patch.object(budget, "ROOT", root),
                patch.object(budget, "LEDGER", root / "ledger.md"),
            ):
                first = budget.reserve("resolution", "rejected", {"sample": 100})
                with self.assertRaises(budget.StopGate):
                    budget.charge_rejection(
                        first, {"http_status": 500, "pre_generation": False}, "failure"
                    )
                budget.charge_rejection(
                    first,
                    {"http_status": 400, "pre_generation": True},
                    "redacted receipt",
                )
                row = budget.entries()[0]
                self.assertEqual(row["status"], "rejected_charged")
                self.assertIsNone(row["usage"])
                self.assertIsNone(row["raw_usd"])
                self.assertEqual(row["charged_usd"], row["reservation_usd"])
                self.assertEqual(budget.totals()["reserved_usd"], 0)
                budget.reserve("resolution", "next request", {"sample": 100})
                budget._ACTIVE.clear()

    def test_transport_adapter_tries_once(self):
        import asyncio
        from types import SimpleNamespace
        from unittest.mock import AsyncMock, Mock

        import pilot

        sender = AsyncMock(return_value=None)
        client = SimpleNamespace(
            holder=SimpleNamespace(execute_with_retries=None, aclient=Mock()),
            _send_asample_request=sender,
        )
        service = Mock()
        service.create_sampling_client.return_value.result.return_value = client
        pilot.new_sampler(service)
        attempts = []

        async def failing_call():
            attempts.append(True)
            raise RuntimeError("local transport failure")

        with self.assertRaises(RuntimeError):
            asyncio.run(client.holder.execute_with_retries(failing_call))
        self.assertEqual(len(attempts), 1)
        with self.assertRaisesRegex(pilot.StopGate, "no automatic resubmission"):
            asyncio.run(client._send_asample_request())
        self.assertEqual(sender.await_count, 1)

    def test_caps_and_unresolved_usage(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch

        import budget

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "COSTS.md").write_text(
                "## Ledger\n\n## Storage ledger\nunchanged\n"
            )
            with (
                patch.object(budget, "ROOT", root),
                patch.object(budget, "LEDGER", root / "ledger.md"),
            ):
                with self.assertRaises(budget.StopGate):
                    budget.reserve("resolution", "over cap", {"sample": 400000})
                request = budget.reserve("resolution", "one sample", {"sample": 100})
                budget._ACTIVE.clear()  # Simulate an interrupted request from another process.
                with self.assertRaises(budget.StopGate):
                    budget.reserve("resolution", "blocked while pending", {"sample": 1})
                budget.reconcile(request, {"sample": 50}, "local test receipt")
                self.assertAlmostEqual(budget.totals()["charged_usd"], 0.000075)
                self.assertEqual(budget.totals()["reserved_usd"], 0)
                with self.assertRaises(budget.StopGate):
                    budget.reconcile(request, {"sample": 50}, "duplicate")

    def test_parallel_reservations_include_pending_cost(self):
        import tempfile
        from concurrent.futures import ThreadPoolExecutor
        from pathlib import Path
        from unittest.mock import patch

        import budget

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "COSTS.md").write_text("## Ledger\n\n## Storage ledger\n")
            with (
                patch.object(budget, "ROOT", root),
                patch.object(budget, "LEDGER", root / "ledger.md"),
                patch.object(budget, "_ACTIVE", set()),
                patch.object(budget, "_BLOCKED", False),
            ):

                def attempt(_):
                    try:
                        return budget.reserve(
                            "resolution", "parallel", {"sample": 100000}
                        )
                    except budget.StopGate:
                        return None

                with ThreadPoolExecutor(max_workers=8) as pool:
                    requests = list(pool.map(attempt, range(8)))
                self.assertEqual(sum(r is not None for r in requests), 3)
                self.assertAlmostEqual(budget.totals()["reserved_usd"], 0.45)
                budget.block_new_spend()
                with self.assertRaises(budget.StopGate):
                    budget.reserve("resolution", "blocked", {"sample": 1})

    def test_resume_reuses_completed_receipt(self):
        from types import SimpleNamespace
        from unittest.mock import patch

        import pilot

        saved = {
            "icon_id": "fixture",
            "side": 256,
            "temperature": 0.0,
            "samples": [{"parse_ok": False}],
            "run_id": "resolution-v2",
            "effort": 0.0,
            "max_tokens": 4096,
        }
        import hashlib

        saved["template_sha256"] = hashlib.sha256(
            (pilot.ROOT / "prompt.md").read_bytes()
        ).hexdigest()
        saved.update(
            prompt_sha256=hashlib.sha256(b"fixture prompt").hexdigest(),
            seed=pilot.CFG["analysis"]["seed"],
            model_identity=pilot.MODEL,
        )
        entry = {
            "phase": "resolution",
            "status": "completed",
            "evidence": "fixture.md",
            "label": "fixture side=256 temperature=0.0",
        }
        with (
            patch.object(pilot, "entries", return_value=[entry]),
            patch.object(pilot, "read_record", return_value=saved),
            patch.object(
                pilot,
                "prompt",
                return_value=SimpleNamespace(model_dump_json=lambda: "fixture prompt"),
            ),
        ):
            # A bare object has no SDK sample method. Reuse must avoid invoking it.
            result = pilot.raw_samples(object(), {"id": "fixture"}, 256, "resolution")
            self.assertEqual(result, saved)
            saved["seed"] += 1
            with self.assertRaisesRegex(
                pilot.StopGate, "changed or missing request identity"
            ):
                pilot.raw_samples(object(), {"id": "fixture"}, 256, "resolution")


if __name__ == "__main__":
    unittest.main()

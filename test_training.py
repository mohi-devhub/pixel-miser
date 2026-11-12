# Purpose: verify amended rewards and metered cookbook adapters before paid training.
# Scope: local generated examples and fake SDK receipts; no network calls.
import asyncio
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import tinker

import budget
from artifacts import ROOT, read_record
from dsl import render
from reward import score, training_reward


class TrainingTests(unittest.TestCase):
    def test_shared_seed_groups_block_before_spend(self):
        from sampling_audit import guard_group

        with self.assertRaises(budget.StopGate):
            guard_group(4, 1729)
        guard_group(1, 1729)
        guard_group(4, None)

    def test_sampling_future_ownership_uses_sdk_positional_prompt(self):
        from unittest.mock import AsyncMock, Mock

        from pilot import new_sampler

        prompt = object()
        client = SimpleNamespace(
            holder=SimpleNamespace(aclient=Mock(), execute_with_retries=None),
            _send_asample_request=AsyncMock(
                return_value=SimpleNamespace(request_id="owned-future")
            ),
        )
        service = Mock()
        service.create_sampling_client.return_value.result.return_value = client
        new_sampler(service)
        context = object()
        client._pixel_contexts[id(prompt)] = context
        asyncio.run(client._send_asample_request(0, 1, prompt))
        self.assertIs(client.holder._pixel_future_contexts["owned-future"], context)

    def test_rs_target_keeps_original_image_chunks(self):
        from sft import datum

        record = read_record(ROOT / "data/train.md")[0]
        original = datum(record)
        selected = datum({**record, "sft_target": "```pixel\npx 0 0 red\n```"})
        original_images = [c for c in original.model_input.chunks if c.type == "image"]
        selected_images = [c for c in selected.model_input.chunks if c.type == "image"]
        self.assertEqual(original_images, selected_images)

    def test_sampling_http_status_is_not_hidden(self):
        import httpx

        from failure_policy import root_error
        from request_policy import EscapedFailure, SamplingResource

        error = tinker.RateLimitError(
            "fixture",
            response=httpx.Response(
                429, request=httpx.Request("POST", "https://fixture.invalid")
            ),
            body={},
        )

        class Resource:
            async def asample(self):
                raise error

        with self.assertRaises(EscapedFailure) as raised:
            asyncio.run(SamplingResource(Resource()).asample())
        self.assertIs(root_error(raised.exception), error)

    def test_owned_result_retry_is_metered_and_reconciled_to_new_attempt(self):
        from contextlib import nullcontext

        from tinker.lib.api_future_impl import _APIFuture

        import failure_policy
        from request_policy import Attempt, install, own_future
        from sft import MeasuredFuture

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "COSTS.md").write_text("## Ledger\n\n## Storage ledger\n")
            with (
                patch.object(budget, "ROOT", root),
                patch.object(budget, "LEDGER", root / "ledger.md"),
                patch.object(failure_policy, "ROOT", root),
                patch("sft.ROOT", root),
                patch.object(budget, "_ACTIVE", set()),
                patch.object(budget, "_BLOCKED", False),
            ):
                for i in range(20):
                    request = budget.reserve("phase1", str(i), {"sample": 1})
                    budget.reconcile(request, {"sample": 1}, "fixture")
                first = budget.reserve("phase1", "fixture", {"train": 100})
                context = Attempt(first, "phase1", "fixture", {"train": 100})
                holder = SimpleNamespace(aclient=lambda _: nullcontext(None))
                install(holder)
                own_future(
                    holder, SimpleNamespace(request_id="fixture-future"), context
                )
                future = SimpleNamespace(holder=holder, request_id="fixture-future")
                error = SimpleNamespace(
                    status_code=0, try_again_body=None, exception=TimeoutError()
                )
                asyncio.run(
                    _APIFuture._handle_transport_error(future, error, None, 0, 0)
                )
                self.assertNotEqual(context.request, first)
                self.assertEqual(budget.entries()[-1]["retry_of"], first)

                async def complete():
                    return SimpleNamespace(metrics={}, loss_fn_outputs=[])

                async def finish():
                    return await MeasuredFuture(complete(), context, 100, "phase1")

                asyncio.run(finish())
                self.assertEqual(budget.entries()[-2]["status"], "failed_charged")
                self.assertEqual(budget.entries()[-1]["status"], "completed")
                self.assertEqual(budget.totals()["reserved_usd"], 0)

    def test_standing_failure_charge_retry_and_rate_gate(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "COSTS.md").write_text("## Ledger\n\n## Storage ledger\n")
            with (
                patch.object(budget, "ROOT", root),
                patch.object(budget, "LEDGER", root / "ledger.md"),
                patch.object(budget, "_ACTIVE", set()),
                patch.object(budget, "_BLOCKED", False),
            ):
                for index in range(20):
                    request = budget.reserve("phase1", str(index), {"sample": 100})
                    budget.reconcile(request, {"sample": 50}, "fixture")
                first = budget.reserve("phase1", "failed", {"sample": 100})
                budget.charge_failure(first, {"transport_error": True}, "fixture")
                self.assertIsNone(budget.entries()[-1]["usage"])
                self.assertEqual(budget.entries()[-1]["charged_usd"], 0.00015)
                budget.failure_gate("phase1")
                retry = budget.reserve(
                    "phase1", "failed", {"sample": 100}, retry_of=first
                )
                with self.assertRaises(budget.StopGate):
                    budget.reserve("phase1", "third", {"sample": 1}, retry_of=first)
                budget.charge_failure(retry, {"http_status": 400}, "fixture")
                with self.assertRaises(budget.StopGate):
                    budget.failure_gate("phase1")

    def test_short_wrong_never_gets_bonus(self):
        reference = "```pixel\nrect 0 0 20 20 red\n```"
        expected = render(reference)
        wrong = score("```pixel\npx 0 0 red\n```", expected, 1)
        calibration = {"T_base": 1000, "L_base": 20}
        self.assertEqual(training_reward(wrong, 1, True, calibration), wrong["F"])
        perfect = score(reference, expected, 1)
        self.assertGreater(training_reward(perfect, 10, True, calibration), 1)
        self.assertEqual(training_reward(perfect, 10, False, calibration), 1)
        self.assertEqual(
            training_reward(perfect, 1000, True, {"T_base": 1000, "L_base": 1}), 1
        )

    def test_only_final_program_is_supervised(self):
        from prompting import renderer
        from sft import datum

        record = read_record(ROOT / "data/train.md")[0]
        example = datum(record)
        decoded = renderer().tokenizer.decode(
            [
                int(t)
                for t, w in zip(
                    example.loss_fn_inputs["target_tokens"].data,
                    example.loss_fn_inputs["weights"].data,
                )
                if w
            ]
        )
        self.assertIn(record["reference"], decoded)
        self.assertNotIn("Worked example", decoded)
        self.assertNotIn("Thinking effort", decoded)
        self.assertTrue(decoded.endswith("<|content_model_end_sampling|>"))

    def test_rl_dataclass_receipt_reconciles_before_return(self):
        import rl

        class Client:
            holder = SimpleNamespace(execute_with_retries=None)

            async def _send_asample_request(self):
                pass

            async def sample(self, *args, **kwargs):
                return tinker.SampleResponse(
                    sequences=[
                        tinker.SampledSequence(
                            stop_reason="stop",
                            sequence_id="local",
                            _tokens_list=[3, 4],
                            _logprobs_list=[-0.1, -0.2],
                        )
                    ],
                    prompt_cache_hit_tokens=1,
                )

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "COSTS.md").write_text("## Ledger\n\n## Storage ledger\n")
            with (
                patch.object(rl, "ROOT", root),
                patch.object(budget, "ROOT", root),
                patch.object(budget, "LEDGER", root / "ledger.md"),
                patch.object(budget, "_ACTIVE", set()),
                patch.object(budget, "_BLOCKED", False),
            ):
                result = asyncio.run(
                    rl.Sampler(Client(), 0).sample(
                        tinker.ModelInput.from_ints([1, 2]),
                        1,
                        tinker.SamplingParams(max_tokens=4),
                    )
                )
                self.assertEqual(result.sequences[0].tokens, [3, 4])
                self.assertEqual(budget.totals()["reserved_usd"], 0)
                self.assertEqual(
                    budget.entries()[0]["usage"],
                    {"prefill": 1, "cached_prefill": 1, "sample": 2},
                )

    def test_storage_gate_before_save(self):
        import sft

        with (
            tempfile.TemporaryDirectory() as directory,
            patch.object(sft, "ROOT", Path(directory)),
            patch.object(
                sft,
                "inspect_storage",
                return_value={
                    "status": "ok",
                    "current_bytes": 79_000_000_000,
                    "aggregate_checkpoint_count": 3,
                    "inventory_checkpoint_count": 3,
                },
            ),
            patch.object(
                sft,
                "checkpoint_size_basis",
                return_value={
                    "existing_checkpoints": [
                        {
                            "base_model": sft.MODEL,
                            "lora_rank": 8,
                            "checkpoint_type": "training",
                            "size_bytes": 12_000_000_000,
                        }
                    ]
                },
            ),
            self.assertRaises(budget.StopGate),
        ):
            sft.storage_guard("test")

    def test_http_retry_disabled_at_transport_boundary(self):
        import httpx
        from tinker._client import AsyncTinker

        from sft import disable_retries

        calls = []

        def respond(request):
            calls.append(request.url.path)
            return httpx.Response(500, json={"message": "local test failure"})

        async def exercise():
            client = AsyncTinker(
                api_key="tml-local-test-fixture",
                base_url="https://fixture.invalid",
                http_client=httpx.AsyncClient(transport=httpx.MockTransport(respond)),
            )
            pool = SimpleNamespace(_constructor_kwargs={}, _clients=[client])
            holder = SimpleNamespace(
                _constructor_kwargs={}, _client_pools={"train": pool}, _auth_pool=None
            )
            disable_retries(holder)
            self.assertEqual(holder._constructor_kwargs["max_retries"], 0)
            self.assertEqual(pool._constructor_kwargs["max_retries"], 0)
            try:
                with self.assertRaises(tinker.APIStatusError):
                    await client.get("/local-test", cast_to=object)
            finally:
                await client.close()

        asyncio.run(exercise())
        self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main()

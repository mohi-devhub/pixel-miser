# Purpose: apply one metered retry across submission and accepted-result retrieval.
# Scope: pinned SDK adapters; protocol pending responses do not resubmit model work.
from contextlib import contextmanager
from dataclasses import dataclass, field

import tinker

from budget import reserve
from failure_policy import retain_failure


class EscapedFailure(RuntimeError):
    pass


class AttemptsExhausted(RuntimeError):
    def __init__(self, receipt):
        self.receipt = receipt
        super().__init__("metered request retry exhausted")


@dataclass
class Attempt:
    request: str
    phase: str
    label: str
    upper: dict
    protection: float = 0
    retries: int = 0
    metadata: dict = field(default_factory=dict)

    def failed(self, error):
        receipt = retain_failure(self.request, self.phase, error, self.metadata)
        if self.retries:
            receipt["retry_exhausted"] = True
            raise AttemptsExhausted(receipt) from error
        parent = self.request
        self.request = reserve(
            self.phase, self.label, self.upper, self.protection, retry_of=parent
        )
        self.retries += 1


def own_future(holder, response, context):
    holder._pixel_future_contexts[response.request_id] = context


def install(holder):
    if getattr(holder, "_pixel_policy_installed", False):
        return
    holder._pixel_policy_installed = True
    holder._pixel_future_contexts = {}
    if hasattr(holder, "_client_config"):
        holder._client_config = holder._client_config.model_copy(
            update={"sample_use_retrieve_futures": False}
        )
    original_connection = holder.aclient

    @contextmanager
    def connection(pool_type):
        with original_connection(pool_type) as http:
            yield SamplingHTTP(http) if pool_type.value == "sample" else http

    holder.aclient = connection

    # The SDK normalizes errors before its unbounded poll retry loop. Override
    # only its transport-error dispatch for owned paid futures, preserving 408
    # queue-state messages, which mean the accepted operation is still pending.
    from tinker.lib.api_future_impl import _APIFuture

    if not getattr(_APIFuture, "_pixel_dispatch_installed", False):
        original_dispatch = _APIFuture._handle_transport_error

        async def dispatch(future, error, state, iteration, start_time):
            context = getattr(future.holder, "_pixel_future_contexts", {}).get(
                future.request_id
            )
            pending = (
                error.status_code == 408
                and error.try_again_body
                and "queue_state" in error.try_again_body
            )
            if context is not None and not pending:
                context.failed(error.exception)
                return
            return await original_dispatch(future, error, state, iteration, start_time)

        _APIFuture._handle_transport_error = dispatch
        _APIFuture._pixel_dispatch_installed = True


class SamplingHTTP:
    def __init__(self, client):
        self.client = client

    def __getattr__(self, name):
        return getattr(self.client, name)

    @property
    def sampling(self):
        return SamplingResource(self.client.sampling)


class SamplingResource:
    def __init__(self, resource):
        self.resource = resource

    def __getattr__(self, name):
        return getattr(self.resource, name)

    async def asample(self, *args, **kwargs):
        try:
            return await self.resource.asample(*args, **kwargs)
        except tinker.APIStatusError as error:
            # Prevent SDK asample from hiding 429/402 behind a None return.
            raise EscapedFailure("sampling HTTP submission failed") from error

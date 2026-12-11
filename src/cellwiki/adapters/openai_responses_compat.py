"""Defensive stream coercion for third-party OpenAI Responses API gateways.

Third-party gateways implementing the OpenAI Responses SSE protocol sometimes
emit ``response.output_item.added`` or ``response.output_item.done`` payloads
whose ``item`` fails strict union validation in the installed ``openai`` SDK
and falls back to a raw ``dict``. ``langchain-openai`` reads ``chunk.item.type``
directly without checking for ``dict``, raising ``AttributeError``.

This module mirrors :mod:`cellwiki.adapters.openai_reasoning_content` by
isolating that provider quirk in a small ``ChatOpenAI`` subclass that wraps
``stream=True`` responses and coerces ``dict`` items into attribute-accessible
proxies with ``model_dump`` support.
"""

from __future__ import annotations

from collections.abc import Iterator
from functools import wraps
from typing import Any

from langchain_openai import ChatOpenAI

__all__ = ["ChatOpenAIResponsesCompat", "coerce_responses_stream_chunk"]


class _DictItemProxy:
    """Attribute-accessible proxy for raw dict items in Responses SSE events."""

    def __init__(self, data: dict[str, Any]) -> None:
        self._raw = data

    def __getattr__(self, name: str) -> Any:
        if name.startswith("_"):
            raise AttributeError(name)
        if name not in self._raw:
            return None
        val = self._raw[name]
        if isinstance(val, dict):
            return _DictItemProxy(val)
        if isinstance(val, list):
            return [_DictItemProxy(entry) if isinstance(entry, dict) else entry for entry in val]
        return val

    def model_dump(
        self,
        *,
        exclude_none: bool = False,
        mode: str = "python",
        **kwargs: Any,
    ) -> dict[str, Any]:
        del mode, kwargs
        if exclude_none:
            return {k: v for k, v in self._raw.items() if v is not None}
        return dict(self._raw)


class _ChunkWithWrappedItem:
    """Transparent chunk wrapper replacing a dict ``item`` with ``_DictItemProxy``."""

    def __init__(self, chunk: Any, item: _DictItemProxy) -> None:
        self._chunk = chunk
        self.item = item

    def __getattr__(self, name: str) -> Any:
        return getattr(self._chunk, name)


def coerce_responses_stream_chunk(chunk: Any) -> Any:
    """Ensure Responses stream chunks expose attribute access on ``chunk.item``."""
    if isinstance(chunk, dict):
        return _DictItemProxy(chunk)
    # Some gateways omit these required Response fields; fill them so SDK validation
    # succeeds instead of falling back to a construct() whose ``output`` stays raw dicts.
    response = getattr(chunk, "response", None)
    if isinstance(response, dict):
        response.setdefault("tool_choice", "auto")
        response.setdefault("parallel_tool_calls", True)
    item = getattr(chunk, "item", None)
    if isinstance(item, dict):
        return _ChunkWithWrappedItem(chunk, _DictItemProxy(item))
    return chunk


class _ResponsesStreamProxy:
    """Context-manager and iterator proxy coercing streamed Responses chunks."""

    def __init__(self, inner: Any) -> None:
        self._inner = inner
        self._entered: Any = None

    def __enter__(self) -> _ResponsesStreamProxy:
        enter_fn = getattr(self._inner, "__enter__", None)
        if callable(enter_fn):
            self._entered = enter_fn()
        return self

    def __exit__(self, *args: Any) -> Any:
        exit_fn = getattr(self._inner, "__exit__", None)
        if callable(exit_fn):
            return exit_fn(*args)
        return False

    def __iter__(self) -> Iterator[Any]:
        source = self._entered if self._entered is not None else self._inner
        for chunk in source:
            yield coerce_responses_stream_chunk(chunk)

    def close(self) -> None:
        close_fn = getattr(self._inner, "close", None)
        if callable(close_fn):
            close_fn()

    def __getattr__(self, name: str) -> Any:
        target = self._entered if self._entered is not None else self._inner
        return getattr(target, name)


def _patch_langchain_chunk_converter() -> None:
    """Coerce chunks at langchain's single conversion point.

    The per-client ``create`` wrapper below was observed to be bypassed under
    concurrent runs (raw dict ``chunk.item`` reached langchain), so also coerce here.
    """
    from langchain_openai.chat_models import base as lc_base

    original = lc_base._convert_responses_chunk_to_generation_chunk
    if getattr(original, "_cw_coerced", False):
        return

    @wraps(original)
    def _converter(chunk: Any, *args: Any, **kwargs: Any) -> Any:
        return original(coerce_responses_stream_chunk(chunk), *args, **kwargs)

    setattr(_converter, "_cw_coerced", True)
    lc_base._convert_responses_chunk_to_generation_chunk = _converter


_patch_langchain_chunk_converter()


class ChatOpenAIResponsesCompat(ChatOpenAI):
    """ChatOpenAI subclass coercing dict ``item`` values in Responses streams."""

    def model_post_init(self, __context: Any) -> None:
        super().model_post_init(__context)
        root_client = getattr(self, "root_client", None)
        responses = getattr(root_client, "responses", None)
        create_fn = getattr(responses, "create", None)
        if responses is None or not callable(create_fn):
            return
        if getattr(create_fn, "_cw_responses_wrapped", False):
            return

        @wraps(create_fn)
        def _wrapped_create(*args: Any, **kwargs: Any) -> Any:
            result = create_fn(*args, **kwargs)
            if kwargs.get("stream"):
                return _ResponsesStreamProxy(result)
            return result

        setattr(_wrapped_create, "_cw_responses_wrapped", True)
        responses.create = _wrapped_create

"""Minimal OpenAI-compatible client for TrustedRouter."""

from __future__ import annotations

import os
from typing import Any, Sequence

from openai import OpenAI

BASE_URL = "https://api.trustedrouter.com/v1"
DEFAULT_MODEL = "deepseek/deepseek-v4-1-flash-1017-uncensored"
API_KEY_ENV = "TRUSTEDROUTER_API_KEY"


class ConfigurationError(RuntimeError):
    """Raised when required configuration is missing."""


def api_key_from_env() -> str:
    """Return the API key from TRUSTEDROUTER_API_KEY, or raise ConfigurationError."""
    key = os.environ.get(API_KEY_ENV, "").strip()
    if not key:
        raise ConfigurationError(
            f"{API_KEY_ENV} is not set. Export it in your shell or workspace secrets; "
            "never commit it to the repository."
        )
    return key


def create_client(api_key: str | None = None, base_url: str = BASE_URL) -> OpenAI:
    """Create an OpenAI client pointed at TrustedRouter."""
    return OpenAI(api_key=api_key or api_key_from_env(), base_url=base_url)


def chat(
    prompt: str,
    *,
    client: Any | None = None,
    model: str = DEFAULT_MODEL,
    messages: Sequence[dict[str, str]] | None = None,
    **kwargs: Any,
) -> str:
    """Send a single completion request and return the assistant text."""
    client = client or create_client()
    if messages is None:
        messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=list(messages),
        **kwargs,
    )
    return response.choices[0].message.content or ""

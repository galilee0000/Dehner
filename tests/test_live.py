"""Live smoke test against TrustedRouter.

Skipped unless TRUSTEDROUTER_API_KEY is set and RUN_LIVE_TESTS=1.
"""

import os

import pytest

from dehner import DEFAULT_MODEL, chat

pytestmark = pytest.mark.skipif(
    not (os.environ.get("TRUSTEDROUTER_API_KEY") and os.environ.get("RUN_LIVE_TESTS") == "1"),
    reason="set TRUSTEDROUTER_API_KEY and RUN_LIVE_TESTS=1 to call the live API",
)


@pytest.mark.live
def test_live_smoke():
    reply = chat("Reply with the single word OK", model=DEFAULT_MODEL, max_tokens=5)
    assert "ok" in reply.strip().lower()

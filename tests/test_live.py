"""Live smoke test against TrustedRouter.

Runs on every pytest invocation when TRUSTEDROUTER_API_KEY is set; skipped otherwise.
"""

import os

import pytest

from dehner import DEFAULT_MODEL, chat

pytestmark = pytest.mark.skipif(
    not os.environ.get("TRUSTEDROUTER_API_KEY"),
    reason="set TRUSTEDROUTER_API_KEY to call the live API",
)


@pytest.mark.live
def test_live_smoke():
    reply = chat("Reply with the single word OK", model=DEFAULT_MODEL, max_tokens=5)
    assert "ok" in reply.strip().lower()

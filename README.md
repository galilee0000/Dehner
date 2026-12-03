# Dehner

OpenAI-compatible client for [TrustedRouter](https://trustedrouter.com), defaulting to
`deepseek/deepseek-v4-1-flash-1017-uncensored`.

## Setup

```sh
uv sync
export TRUSTEDROUTER_API_KEY=...   # never commit this
```

The client always reads the key from `TRUSTEDROUTER_API_KEY`; it is not accepted from
command-line arguments or checked into `.env` files.

## Usage

```python
from dehner import chat

print(chat("Reply with OK", max_tokens=5))
```

Override the model or pass extra request options:

```python
from dehner import chat

chat("Summarise this", model="deepseek/deepseek-v4.1-flash", temperature=0.2)
```

## Configuration

| Setting | Value |
| --- | --- |
| Base URL | `https://api.trustedrouter.com/v1` |
| API key | `TRUSTEDROUTER_API_KEY` |
| Default model | `deepseek/deepseek-v4-1-flash-1017-uncensored` |

## Tests

```sh
uv run pytest                   # unit tests; live smoke test runs when the key is set
uv run pytest -m "not live"     # skip the live call
```

The live test is skipped when `TRUSTEDROUTER_API_KEY` is absent, so the suite still
passes without credentials.

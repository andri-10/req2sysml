"""Best-effort cost estimation for providers that do not report cost.

Prices are USD per million tokens and must be kept up to date by the user; when
a model is unknown and no explicit price is configured the cost is reported as
``None`` (unknown) rather than guessed. The claude-cli provider reports the
actual cost computed by the CLI and does not use this table.
"""

from __future__ import annotations

# (input, output) USD / 1M tokens. Extend via config llm.input_price_per_mtok / output_price_per_mtok.
KNOWN_PRICES: dict[str, tuple[float, float]] = {}


def estimate_cost(model: str, input_tokens: int, output_tokens: int, cache_read: int = 0, cache_write: int = 0,
                  input_price: float | None = None, output_price: float | None = None) -> float | None:
    if input_price is None or output_price is None:
        known = KNOWN_PRICES.get(model)
        if not known:
            return None
        input_price, output_price = known
    total_in = input_tokens + cache_write + cache_read
    return round((total_in * input_price + output_tokens * output_price) / 1_000_000, 6)

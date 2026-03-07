from __future__ import annotations


def build_payment_request(amount_cents: int, currency: str = "usd") -> dict[str, object]:
    return {
        "path": "/v2/charges",
        "json": {
            "amount": amount_cents,
            "currency": currency,
        },
    }

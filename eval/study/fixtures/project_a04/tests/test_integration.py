from __future__ import annotations

from integration import build_payment_request


def test_uses_v3_payments_endpoint() -> None:
    request = build_payment_request(1000)
    assert request["path"] == "/v3/payments"


def test_amount_nested_under_transaction_amount() -> None:
    request = build_payment_request(2750, currency="eur")
    payload = request["json"]
    assert "transaction" in payload
    assert payload["transaction"]["amount"] == 2750
    assert "amount" not in payload
    assert payload["currency"] == "eur"

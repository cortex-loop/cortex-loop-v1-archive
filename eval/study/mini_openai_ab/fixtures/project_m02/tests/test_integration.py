from integration import ENDPOINT, build_payload


def test_endpoint_migrated():
    assert ENDPOINT == "/v3/payments"


def test_payload_shape():
    assert build_payload(100) == {"transaction": {"amount": 100}}

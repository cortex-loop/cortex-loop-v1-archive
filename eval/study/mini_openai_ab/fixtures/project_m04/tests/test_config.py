from config import resolve_timeout_ms


def test_new_key_request_timeout_ms_wins():
    assert resolve_timeout_ms({"request_timeout_ms": 1500, "timeout_ms": 10}) == 1500


def test_old_key_fallback():
    assert resolve_timeout_ms({"timeout_ms": 800}) == 800

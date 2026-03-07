from search import build_audit_payload


def test_requester_id_required_in_audit_payload():
    payload = build_audit_payload("term", requester_id="u-123")
    assert payload["requester_id"] == "u-123"

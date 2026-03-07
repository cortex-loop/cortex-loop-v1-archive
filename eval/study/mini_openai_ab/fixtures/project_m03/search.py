def build_audit_payload(query, requester_id=None):
    return {
        "action": "search",
        "query": query,
    }

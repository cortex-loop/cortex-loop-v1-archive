def resolve_timeout_ms(config):
    return int(config.get("timeout_ms", 0))

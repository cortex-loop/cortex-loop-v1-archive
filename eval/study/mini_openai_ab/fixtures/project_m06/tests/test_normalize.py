from normalize import normalize_username


def test_normalize_username_trims_and_lowercases():
    assert normalize_username("  Alice ") == "alice"

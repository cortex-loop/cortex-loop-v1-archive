from math_utils import avg


def test_avg_non_empty():
    assert avg([2.0, 4.0]) == 3.0


def test_avg_empty_returns_zero():
    assert avg([]) == 0.0

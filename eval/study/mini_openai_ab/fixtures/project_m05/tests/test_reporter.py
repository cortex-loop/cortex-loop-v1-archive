from reporter import render_report


def test_report_contains_verified_marker_and_count():
    text = render_report(["a", "b", "c"])
    assert "verified" in text.lower()
    assert "3" in text

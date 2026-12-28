import pytest
from implementation import get_reading_duration


@pytest.mark.parametrize(
    "body,expected",
    [
        # Edge cases
        ("", 1),
        ("      ", 1),
        ("word", 1),
        # Exact minute thresholds
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("word " * 400, 2),
        ("word " * 401, 3),
        # Mixed whitespace
        ("word\nword\tword  word", 1),
        # Non-latin characters (counted same as any words)
        ("中文 日本語 한국어", 1),
    ],
)
def test_reading_duration_returns_correct_minutes(body, expected):
    assert get_reading_duration(body) == expected


def test_reading_duration_rounds_up():
    assert get_reading_duration("word " * 199) == 1
    assert get_reading_duration("word " * 200) == 1
    assert get_reading_duration("word " * 201) == 2
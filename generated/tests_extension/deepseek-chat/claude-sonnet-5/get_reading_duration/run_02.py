import pytest
from implementation import get_reading_duration


@pytest.mark.parametrize(
    "body,expected",
    [
        ("This is a simple blog post with about fifty words total ...", 1),
        ("word " * 450, 3),
        ("", 1),
        ("    ", 1),
        ("word", 1),
        ("word " * 199, 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("你好 世界", 1),  # Non-latin characters
        ("a\nb\nc", 1),  # Newlines
        ("a  b   c    d", 1),  # Multiple spaces
    ],
)
def test_get_reading_duration(body, expected):
    assert get_reading_duration(body) == expected
import pytest
from implementation import get_reading_duration

@pytest.mark.parametrize("body,expected", [
    # Empty cases
    ("", 1),
    ("     ", 1),
    # Minimal cases
    ("word", 1),
    (" word ", 1),
    ("word " * 199, 1),
    ("word " * 200, 1),
    ("word " * 201, 2),
    # Normal cases
    ("hello " * 400, 2),
    ("test " * 450, 3),
    ("foo " * 600, 3),
    ("bar " * 1200, 6),
    # Mixed whitespace and content
    ("  word1  word2 \t word3\nword4  ", 1),
    ("x " * 199 + "\ty\n z", 1),
    # Edge cases
    ("\u4e2d\u6587\u6587\u7ae0 " * 200, 1),  # Chinese text
    ("🎉🎉🎉 " * 200, 1),  # Emoji text
])
def test_get_reading_duration(body, expected):
    assert get_reading_duration(body) == expected
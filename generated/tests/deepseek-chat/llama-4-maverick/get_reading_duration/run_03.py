import pytest
from implementation import get_reading_duration

@pytest.mark.parametrize("body, expected", [
    # Empty string or whitespace-only
    ("", 1),
    ("    ", 1),
    # Short strings (less than 200 words)
    ("Hello", 1),
    ("This is a simple blog post with about fifty words total ...", 1),
    (("word " * 50).strip(), 1),  # 50 words
    # Rounding up edge cases
    (("word " * 200).strip(), 1),  # Exactly 200 words
    (("word " * 201).strip(), 2),  # Just over 200 words
    (("word " * 399).strip(), 2),  # Just under 400 words
    (("word " * 400).strip(), 2),  # Exactly 400 words
    (("word " * 401).strip(), 3),  # Just over 400 words
    # Long strings
    ("word " * 450, 3),
    # Non-Latin characters
    ("中文 测试 文字", 1),
    ("测试 " * 200, 1),
    ("测试 " * 201, 2),
])
def test_get_reading_duration(body, expected):
    assert get_reading_duration(body) == expected

def test_get_reading_duration_with_excessive_whitespace():
    assert get_reading_duration("word    word   word") == 1
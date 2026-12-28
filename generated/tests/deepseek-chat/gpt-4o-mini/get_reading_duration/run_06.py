import pytest
from implementation import get_reading_duration

@pytest.mark.parametrize(
    "input_str,expected_output",
    [
        # Empty string or whitespace-only should return 1
        ("", 1),
        ("      ", 1),
        ("\n\t\r", 1),
        # Short text (less than 200 words) should return 1
        ("This is a short blog post", 1),
        ("word " * 199, 1),  # 199 words
        # Exactly 200 words should return 1
        ("word " * 200, 1),
        # Just above 200 words should return 2
        ("word " * 201, 2),
        ("word " * 399, 2),
        ("word " * 400, 2),
        ("word " * 401, 3),
        # Long text cases
        ("word " * 450, 3),
        ("word " * 600, 3),
        ("word " * 601, 4),
        # Non-Latin characters (treated same as regular words)
        ("中文 测试 文字", 1),  # 3 "words"
        ("한글 테스트", 1),  # 2 "words"
    ],
)
def test_reading_duration(input_str, expected_output):
    assert get_reading_duration(input_str) == expected_output
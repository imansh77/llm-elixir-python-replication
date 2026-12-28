# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

@pytest.mark.parametrize(
    "body,expected",
    [
        ("", 1),  # Empty string
        ("    ", 1),  # Only whitespace
        ("\n\t  \n", 1),  # Whitespace with newlines and tabs
        ("word", 1),  # Single word
        ("word " * 199, 1),  # 199 words, just under 1 minute
        ("word " * 200, 1),  # Exactly 200 words, 1 minute
        ("word " * 201, 2),  # 201 words, just over 1 minute
        ("word " * 400, 2),  # 400 words, exactly 2 minutes
        ("word " * 450, 3),  # 450 words, 3 minutes
        ("word " * 600, 3),  # 600 words, exactly 3 minutes
        ("word " * 601, 4),  # 601 words, just over 3 minutes
        ("This is a simple blog post with about fifty words total. " * 1, 1),  # ~12 words
        ("This is a simple blog post with about fifty words total. " * 5, 2),  # ~60 words
        ("This is a simple blog post with about fifty words total. " * 20, 5),  # ~240 words
        ("你好 世界", 1),  # Non-latin, two words
        ("你好 世界 " * 100, 1),  # Non-latin, 200 words
        ("你好 世界 " * 201, 3),  # Non-latin, 402 words
        ("word\nword\nword", 1),  # Words separated by newlines
        ("word\tword\tword", 1),  # Words separated by tabs
        ("word\n\tword  word", 1),  # Mixed whitespace
    ]
)
def test_get_reading_duration_various_cases(body, expected):
    # Act
    result = get_reading_duration(body)
    # Assert
    assert result == expected

class TestGetReadingDuration:
    def test_minimum_duration_for_empty_string(self):
        # Arrange
        body = ""
        # Act
        duration = get_reading_duration(body)
        # Assert
        assert duration == 1

    def test_minimum_duration_for_whitespace_only(self):
        # Arrange
        body = "    \n\t   "
        # Act
        duration = get_reading_duration(body)
        # Assert
        assert duration == 1

    def test_exactly_one_minute(self):
        # Arrange
        body = "word " * 200
        # Act
        duration = get_reading_duration(body)
        # Assert
        assert duration == 1

    def test_just_over_one_minute(self):
        # Arrange
        body = "word " * 201
        # Act
        duration = get_reading_duration(body)
        # Assert
        assert duration == 2

    def test_large_input_multiple_minutes(self):
        # Arrange
        body = "word " * 999
        # Act
        duration = get_reading_duration(body)
        # Assert
        assert duration == 5

    def test_non_latin_characters(self):
        # Arrange
        body = "你好 世界 " * 100  # 200 words
        # Act
        duration = get_reading_duration(body)
        # Assert
        assert duration == 1

    def test_mixed_whitespace(self):
        # Arrange
        body = "word\nword\tword  word"
        # Act
        duration = get_reading_duration(body)
        # Assert
        assert duration == 1

    def test_long_text_with_irregular_spacing(self):
        # Arrange
        body = ("word  " * 100 + "\n" + "   word\t" * 100 + "word\n" * 100)
        # Act
        duration = get_reading_duration(body)
        # Assert
        # 100 + 100 + 100 = 300 words
        assert duration == 2
# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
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
        ]
    )
    def test_basic_cases(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_minimum_duration_for_empty_and_short_inputs(self):
        # Arrange
        cases = [
            "",
            " ",
            "\n",
            "\t",
            "   \n\t   ",
        ]
        # Act & Assert
        for body in cases:
            assert get_reading_duration(body) == 1

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个测试。"  # No spaces, should count as 1 word
        japanese_text = "これはテストです。"  # No spaces, should count as 1 word
        mixed_text = "word 这是一个测试。 word"  # 3 words
        # Act & Assert
        assert get_reading_duration(chinese_text) == 1
        assert get_reading_duration(japanese_text) == 1
        assert get_reading_duration(mixed_text) == 1

    def test_multiple_spaces_and_newlines(self):
        # Arrange
        body = "word   word\nword\tword    word"
        # 5 words, should be 1 minute
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 50  # 10,000 / 200 = 50

    def test_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word word word   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_only_newlines_and_tabs(self):
        # Arrange
        body = "\n\n\t\t"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_exactly_on_minute_boundary(self):
        # Arrange
        body = "word " * 200  # 200 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_just_over_minute_boundary(self):
        # Arrange
        body = "word " * 201  # 201 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2
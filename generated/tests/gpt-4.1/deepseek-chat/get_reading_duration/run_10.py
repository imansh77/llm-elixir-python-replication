# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # Empty string
            ("    ", 1),  # Only whitespace
            ("\n\t  \n", 1),  # Only whitespace with newlines/tabs
            ("word", 1),  # Single word
            ("word " * 199, 1),  # 199 words, just under 200
            ("word " * 200, 1),  # Exactly 200 words
            ("word " * 201, 2),  # 201 words, just over 200
            ("word " * 399, 2),  # 399 words, just under 400
            ("word " * 400, 2),  # Exactly 400 words
            ("word " * 401, 3),  # 401 words, just over 400
            ("word " * 450, 3),  # Example from spec
            ("word " * 600, 3),  # Exactly 600 words
            ("word " * 601, 4),  # 601 words, just over 600
        ]
    )
    def test_basic_word_counts(self, body, expected):
        # Arrange is handled by parametrize
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_minimum_duration_for_empty_and_short_inputs(self):
        # Arrange
        cases = ["", " ", "\n", "\t", "   \n\t  "]
        # Act & Assert
        for body in cases:
            assert get_reading_duration(body) == 1

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个测试。"  # No spaces, should count as 1 word
        japanese_text = "これはテストです。"  # No spaces, should count as 1 word
        mixed_text = "这是一个测试。 test word"  # 3 words
        # Act & Assert
        assert get_reading_duration(chinese_text) == 1
        assert get_reading_duration(japanese_text) == 1
        assert get_reading_duration(mixed_text) == 1

    def test_multiple_spaces_and_newlines(self):
        # Arrange
        body = "word  \n\n  word\tword   word"
        # 4 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_text_with_irregular_spacing(self):
        # Arrange
        body = ("word  \n" * 100) + ("   word\t" * 100)  # 200 words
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
        assert result == 50

    def test_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word word word   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_content(self):
        # Arrange
        body = "Hello, world! 1234\n\n\tAnother line.\n\nEnd."
        # 7 words: ["Hello,", "world!", "1234", "Another", "line.", "End."]
        # Actually 6 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
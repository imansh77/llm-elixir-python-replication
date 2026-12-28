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
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # Exactly 200 words, exactly 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 399, 2),  # 399 words, just under 2 minutes
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 401, 3),  # 401 words, just over 2 minutes
            ("word " * 450, 3),  # 450 words, example from spec
            ("word " * 600, 3),  # 600 words, exactly 3 minutes
            ("word " * 601, 4),  # 601 words, just over 3 minutes
        ]
    )
    def test_basic_word_counts(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_minimum_duration_for_short_text(self):
        # Arrange
        body = "Short post."
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_text(self):
        # Arrange
        body = "word " * 1234
        # Act
        result = get_reading_duration(body)
        # 1234 / 200 = 6.17 -> ceil = 7
        assert result == 7

    def test_text_with_irregular_whitespace(self):
        # Arrange
        body = "This   is\nan\texample   with   irregular   whitespace."
        # 8 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_non_latin_characters(self):
        # Arrange
        body = "这是一个测试。"  # Chinese, no whitespace, should count as 1 word
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_mixed_latin_and_non_latin(self):
        # Arrange
        body = "Hello 世界 this is 混合 text"
        # Should split into 6 words: ['Hello', '世界', 'this', 'is', '混合', 'text']
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_only_newlines(self):
        # Arrange
        body = "\n\n\n"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_tabs_and_spaces(self):
        # Arrange
        body = "\t \t \t"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_multiple_spaces_between_words(self):
        # Arrange
        body = "word  " * 250  # 250 words, extra spaces
        # Act
        result = get_reading_duration(body)
        # 250 / 200 = 1.25 -> ceil = 2
        assert result == 2

    def test_text_with_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word " * 10 + "   "
        # 10 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test."
        # 6 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
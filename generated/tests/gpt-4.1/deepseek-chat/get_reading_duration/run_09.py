# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # Empty string
            ("    ", 1),  # Only whitespace
            ("\n\t  \n", 1),  # Whitespace with newlines/tabs
            ("word", 1),  # Single word
            ("two words", 1),  # Two words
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
    def test_various_word_counts(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_normal_paragraph(self):
        # Arrange
        body = (
            "This is a simple blog post with about fifty words total. "
            "It is meant to test the reading duration function. "
            "The function should return 1 minute for this short post. "
            "Adding a few more words to get closer to fifty."
        )
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_post(self):
        # Arrange
        body = "word " * 450
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    @pytest.mark.parametrize(
        "body,expected",
        [
            ("这是一个中文博客。", 1),  # Chinese, no spaces
            ("这是 一个 中文 博客。", 1),  # Chinese with spaces
            ("слово " * 250, 2),  # Cyrillic, 250 words
            ("こんにちは 世界 " * 200, 1),  # Japanese with spaces, 200 tokens
        ]
    )
    def test_non_latin_characters(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_mixed_content(self):
        # Arrange
        body = "Hello, 世界! This post contains English and 中文 words."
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
        body = "   word " * 10 + "   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word  " * 205  # Double spaces between words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_tabs_and_newlines(self):
        # Arrange
        body = "word\tword\nword\r\nword"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
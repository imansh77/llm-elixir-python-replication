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
            ("word " * 400, 2),  # Exactly 400 words, exactly 2 minutes
            ("word " * 401, 3),  # 401 words, just over 2 minutes
            ("word " * 450, 3),  # Example from spec
            ("word " * 600, 3),  # 600 words, exactly 3 minutes
            ("word " * 601, 4),  # 601 words, just over 3 minutes
        ]
    )
    def test_word_count_boundaries(self, body, expected):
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
            "Adding a few more words to ensure we are close to fifty."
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
            ("这是一个中文博客。", 1),  # Chinese, no whitespace
            ("这是 一个 中文 博客。", 1),  # Chinese with spaces
            ("слово " * 250, 2),  # Cyrillic, 250 words
            ("こんにちは 世界 " * 200, 1),  # Japanese with spaces, 200 words
        ]
    )
    def test_non_latin_and_multilingual(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_mixed_content(self):
        # Arrange
        body = "Hello! 1234 😊\n\n\tword\nword\tword\n\n"
        # Act
        result = get_reading_duration(body)
        # Assert
        # There are 6 words: Hello!, 1234, 😊, word, word, word
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        # 10,000 / 200 = 50
        assert result == 50

    def test_trailing_and_leading_whitespace(self):
        # Arrange
        body = "   word word word   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word    word\tword\nword"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_only_newlines_and_tabs(self):
        # Arrange
        body = "\n\n\t\t\n"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
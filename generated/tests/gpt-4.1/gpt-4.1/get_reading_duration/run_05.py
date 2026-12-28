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
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # Exactly 200 words, 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 450, 3),  # 450 words, 3 minutes
            ("word " * 600, 3),  # 600 words, exactly 3 minutes
            ("word " * 601, 4),  # 601 words, just over 3 minutes
        ]
    )
    def test_basic_word_counts(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_mixed_whitespace_between_words(self):
        # Arrange
        body = "word1\tword2\nword3   word4"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_text_with_irregular_spacing(self):
        # Arrange
        body = ("word " * 100 + "   \n\t" + "word " * 100 + "   " + "word " * 50)
        # 100 + 100 + 50 = 250 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_non_latin_characters(self):
        # Arrange
        body = "你好 世界 这是 一个 测试"  # 5 words (Chinese, whitespace separated)
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters_no_spaces(self):
        # Arrange
        body = "你好世界这是一个测试"  # No spaces, should count as 1 word
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_latin_and_non_latin(self):
        # Arrange
        body = "Hello 你好 world 世界"
        # 4 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # 10000 / 200 = 50
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 50

    def test_minimum_duration_enforced(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_paragraph_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test. Does punctuation affect word count?"
        # 11 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_realistic_paragraph(self):
        # Arrange
        body = (
            "This is a simple blog post with about fifty words total. "
            "It is meant to test the reading duration estimation function. "
            "The function should return 1 minute for this short post, "
            "since it is well under the 200 word threshold."
        )
        # 44 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
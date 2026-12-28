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
            ("word " * 200, 1),  # Exactly 200 words, 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 399, 2),  # 399 words, just under 2 minutes
            ("word " * 400, 2),  # Exactly 400 words, 2 minutes
            ("word " * 401, 3),  # 401 words, just over 2 minutes
            ("word " * 450, 3),  # 450 words, 3 minutes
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
            "The function should return 1 minute for this short post."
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

    def test_empty_body(self):
        # Act
        result = get_reading_duration("")
        # Assert
        assert result == 1

    def test_excessive_whitespace(self):
        # Arrange
        body = "    "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个测试。" * 10  # No spaces, should be counted as one word
        # Act
        result = get_reading_duration(chinese_text)
        # Assert
        assert result == 1

        # Arrange: Chinese text with spaces
        spaced_chinese = "这 是 一 个 测 试 " * 40  # 240 words
        # Act
        result = get_reading_duration(spaced_chinese)
        # Assert
        assert result == 2

    def test_mixed_whitespace(self):
        # Arrange
        body = "word\tword\nword  word"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_minimum_duration_enforced(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

        # Arrange
        body = "   "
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

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word  word    word"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
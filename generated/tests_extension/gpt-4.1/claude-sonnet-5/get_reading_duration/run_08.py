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
            ("word " * 1, 1),  # Single word with trailing space
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # Exactly 200 words, exactly 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 401, 3),  # 401 words, just over 2 minutes
            ("word " * 450, 3),  # 450 words, 2.25 minutes, rounds up to 3
            ("word " * 600, 3),  # 600 words, exactly 3 minutes
            ("word " * 601, 4),  # 601 words, just over 3 minutes
        ]
    )
    def test_basic_word_counts(self, body, expected):
        # Arrange & Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_mixed_whitespace(self):
        # Arrange
        body = "   This   is   a   test   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1  # 4 words

    def test_multiple_lines_and_tabs(self):
        # Arrange
        body = "word1\nword2\tword3  word4"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1  # 4 words

    def test_long_text(self):
        # Arrange
        body = "word " * 1999  # 1999 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 10  # 1999/200 = 9.995, rounds up to 10

    def test_non_latin_characters_with_spaces(self):
        # Arrange
        body = "你好 世界 こんにちは 世界 안녕하세요 세계"
        # Act
        result = get_reading_duration(body)
        # Assert
        # 6 words (split by spaces)
        assert result == 1

    def test_non_latin_characters_without_spaces(self):
        # Arrange
        body = "你好世界こんにちは世界안녕하세요세계"
        # Act
        result = get_reading_duration(body)
        # Assert
        # No spaces, so 1 "word"
        assert result == 1

    def test_mixed_latin_and_non_latin(self):
        # Arrange
        body = "Hello 你好 world 世界"
        # Act
        result = get_reading_duration(body)
        # Assert
        # 4 words
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        # 10000 / 200 = 50
        assert result == 50

    def test_trailing_and_leading_whitespace(self):
        # Arrange
        body = "   word1 word2 word3   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_only_newlines(self):
        # Arrange
        body = "\n\n\n"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_paragraph_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test. How many words? Let's see."
        # Act
        result = get_reading_duration(body)
        # Assert
        # 12 words
        assert result == 1
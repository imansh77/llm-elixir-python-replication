# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string_returns_one(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_whitespace_only_returns_one(self):
        # Arrange
        body = "     \t   \n   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_single_word_returns_one(self):
        # Arrange
        body = "Hello"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_just_under_one_minute_returns_one(self):
        # Arrange
        body = "word " * 199  # 199 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_exactly_one_minute_returns_one(self):
        # Arrange
        body = "word " * 200  # 200 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_just_over_one_minute_returns_two(self):
        # Arrange
        body = "word " * 201  # 201 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_multiple_minutes_rounded_up(self):
        # Arrange
        body = "word " * 450  # 450 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 50

    def test_mixed_whitespace(self):
        # Arrange
        body = "word1\tword2\nword3  word4"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters(self):
        # Arrange
        body = "你好 世界 你好 世界"  # 4 words if split by whitespace
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_non_latin_string(self):
        # Arrange
        body = ("你好 " * 400).strip()  # 400 words if split by whitespace
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word1 word2 word3   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word1    word2     word3"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_paragraph_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test. Let's see: does it work?"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_exactly_two_minutes(self):
        # Arrange
        body = "word " * 400  # 400 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_zero_width_space_does_not_split(self):
        # Arrange
        body = "word1\u200bword2 word3"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_tab_and_newline_handling(self):
        # Arrange
        body = "word1\tword2\nword3"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
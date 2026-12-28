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
        body = "word " * 199
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_exactly_one_minute_returns_one(self):
        # Arrange
        body = "word " * 200
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_just_over_one_minute_returns_two(self):
        # Arrange
        body = "word " * 201
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_two_full_minutes_returns_two(self):
        # Arrange
        body = "word " * 400
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_long_post_returns_correct_minutes(self):
        # Arrange
        body = "word " * 450
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_large_post_multiple_minutes(self):
        # Arrange
        body = "word " * 999
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 5

    def test_mixed_whitespace_between_words(self):
        # Arrange
        body = "word1\tword2\nword3   word4"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters(self):
        # Arrange
        body = "你好 世界 こんにちは 世界"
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

    def test_long_text_with_irregular_spacing(self):
        # Arrange
        body = ("word " * 100 + "   \n\t" + "word " * 150 + "   " + "word " * 49)
        # Total words: 100 + 150 + 49 = 299
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_text_with_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word1 word2 word3   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_only_newlines_and_tabs(self):
        # Arrange
        body = "\n\t\n\t"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test."
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_hyphenated_words(self):
        # Arrange
        body = "state-of-the-art technology is ever-evolving"
        # 6 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_text_with_multiple_lines(self):
        # Arrange
        body = "Line one.\nLine two.\nLine three."
        # 6 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
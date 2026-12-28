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

    def test_under_200_words_returns_one(self):
        # Arrange
        body = "word " * 199
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_exactly_200_words_returns_one(self):
        # Arrange
        body = "word " * 200
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_201_words_returns_two(self):
        # Arrange
        body = "word " * 201
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_400_words_returns_two(self):
        # Arrange
        body = "word " * 400
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_401_words_returns_three(self):
        # Arrange
        body = "word " * 401
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_long_post_multiple_minutes(self):
        # Arrange
        body = "word " * 450
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_non_latin_characters_whitespace_separated(self):
        # Arrange
        body = "你好 世界 你好 世界"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters_no_whitespace(self):
        # Arrange
        body = "你好世界你好世界"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_latin_and_non_latin(self):
        # Arrange
        body = "Hello 世界 Hello 世界"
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

    def test_paragraph_with_punctuation(self):
        # Arrange
        body = "This is a test, with punctuation! Does it work? Yes."
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 1999
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 10

    def test_trailing_and_leading_whitespace(self):
        # Arrange
        body = "   word word word   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
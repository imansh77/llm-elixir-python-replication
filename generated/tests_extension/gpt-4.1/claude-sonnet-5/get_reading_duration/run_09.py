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

    def test_few_words_returns_one(self):
        # Arrange
        body = "This is a test."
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

    def test_just_over_200_words_returns_two(self):
        # Arrange
        body = "word " * 201
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_399_words_returns_two(self):
        # Arrange
        body = "word " * 399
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

    def test_large_post_multiple_minutes(self):
        # Arrange
        body = "word " * 999
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 5

    def test_non_latin_characters_whitespace_separated(self):
        # Arrange
        body = "你好 世界 这是 一个 测试"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters_no_whitespace(self):
        # Arrange
        body = "你好世界这是一个测试"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_latin_and_non_latin(self):
        # Arrange
        body = "Hello 世界 this is 测试"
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

    def test_long_text_with_irregular_whitespace(self):
        # Arrange
        words = ["word"] * 450
        body = "  \n\t ".join(words)
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_paragraph_with_punctuation(self):
        # Arrange
        body = "This, indeed, is a test! Does it work? Yes: it does."
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_minimum_return_value_is_one(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_example_from_specification(self):
        # Arrange
        body = "This is a simple blog post with about fifty words total. " * 5
        # This is 50*5 = 250 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2
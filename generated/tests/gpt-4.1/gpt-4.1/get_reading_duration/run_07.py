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

    def test_450_words_returns_three(self):
        # Arrange
        body = "word " * 450
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_600_words_returns_three(self):
        # Arrange
        body = "word " * 600
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_601_words_returns_four(self):
        # Arrange
        body = "word " * 601
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 4

    def test_non_latin_characters_with_spaces(self):
        # Arrange
        body = "你好 世界 你好 世界"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters_without_spaces(self):
        # Arrange
        body = "你好世界你好世界"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_latin_and_non_latin(self):
        # Arrange
        body = "Hello 你好 world 世界"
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
        body = ("word  \n" * 150) + ("   word\t" * 100)
        # Act
        result = get_reading_duration(body)
        # Assert
        # 150 + 100 = 250 words => 2 minutes
        assert result == 2

    def test_minimum_return_value_is_one(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000
        # Act
        result = get_reading_duration(body)
        # Assert
        # 10000 / 200 = 50
        assert result == 50
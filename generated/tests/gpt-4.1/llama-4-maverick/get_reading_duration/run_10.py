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

    def test_199_words_returns_one(self):
        # Arrange
        body = "word " * 199
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_200_words_returns_one(self):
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

    def test_long_non_latin_string(self):
        # Arrange
        body = ("你好 " * 201).strip()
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

    def test_paragraph_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test. Does punctuation affect word count?"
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
        assert result == 50

    @pytest.mark.parametrize(
        "word_count,expected",
        [
            (0, 1),
            (1, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (800, 4),
            (999, 5),
            (1000, 5),
            (1001, 6),
        ]
    )
    def test_various_word_counts(self, word_count, expected):
        # Arrange
        body = "word " * word_count
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected
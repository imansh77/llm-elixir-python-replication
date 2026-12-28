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

    def test_exactly_400_words_returns_two(self):
        # Arrange
        body = "word " * 400
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_just_over_400_words_returns_three(self):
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

    def test_large_input_multiple_minutes(self):
        # Arrange
        body = "word " * 1234
        # Act
        result = get_reading_duration(body)
        # Assert
        # 1234 / 200 = 6.17 -> ceil = 7
        assert result == 7

    def test_mixed_whitespace(self):
        # Arrange
        body = "word1\tword2\nword3   word4"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters(self):
        # Arrange
        body = "你好 世界 这是 一个 测试"
        # Act
        result = get_reading_duration(body)
        # Assert
        # 6 words, should return 1
        assert result == 1

    def test_long_non_latin_string(self):
        # Arrange
        body = ("你好 " * 250).strip()
        # Act
        result = get_reading_duration(body)
        # Assert
        # 250 words, 250/200 = 1.25 -> ceil = 2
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
        body = "Hello, world! This is a test. How many words? Let's see."
        # Act
        result = get_reading_duration(body)
        # Assert
        # 12 words
        assert result == 1

    def test_realistic_blog_post(self):
        # Arrange
        body = (
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
            "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. "
            "Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. "
            "Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. "
            "Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
        )
        # Act
        result = get_reading_duration(body)
        # Assert
        # 69 words
        assert result == 1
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

    def test_long_post_example(self):
        # Arrange
        body = "word " * 450
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_normal_paragraph(self):
        # Arrange
        body = "This is a simple blog post with about fifty words total. " * 5
        # This is 12 words per sentence * 5 = 60 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters(self):
        # Arrange
        body = "这是一个包含中文字符的博客帖子。" * 10  # No spaces, should count as 1 word
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_latin_and_non_latin(self):
        # Arrange
        body = "word " * 100 + "这是一个测试。" * 5
        # 100 words + 1 word (non-latin, no spaces) = 101 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word    word\tword\nword"
        # Should count as 4 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word word word   "
        # Should count as 3 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000
        # 10000 / 200 = 50
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 50
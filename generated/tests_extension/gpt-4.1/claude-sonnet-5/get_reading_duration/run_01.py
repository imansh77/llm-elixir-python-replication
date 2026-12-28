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

    def test_typical_short_paragraph_returns_one(self):
        # Arrange
        body = "This is a simple blog post with about fifty words total. " * 1
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_post_multiple_minutes(self):
        # Arrange
        body = "word " * 450  # 450 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_large_post_exact_multiple(self):
        # Arrange
        body = "word " * 600  # 600 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_large_post_not_exact_multiple(self):
        # Arrange
        body = "word " * 601  # 601 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 4

    def test_non_latin_characters_with_spaces(self):
        # Arrange
        body = "你好 世界 这是 一个 测试"  # 5 words (Chinese, but with spaces)
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_non_latin_characters_without_spaces(self):
        # Arrange
        body = "你好世界这是一个测试"  # No spaces, should count as 1 word
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_content(self):
        # Arrange
        body = "Hello 你好 world 世界"  # 4 words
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
        body = ("word\t" * 100) + ("   word\n" * 100)  # 200 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_body_with_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word word word   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # Empty string
            ("    ", 1),  # Only whitespace
            ("\n\t  \n", 1),  # Whitespace with newlines and tabs
            ("word", 1),  # Single word
            ("word " * 1, 1),  # Single word with trailing space
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # Exactly 200 words, 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 401, 3),  # 401 words, just over 2 minutes
            ("word " * 450, 3),  # 450 words, 3 minutes
            ("word " * 600, 3),  # 600 words, exactly 3 minutes
            ("word " * 601, 4),  # 601 words, just over 3 minutes
            ("This is a simple blog post with about fifty words total. " * 1, 1),  # Short paragraph
            ("This is a simple blog post with about fifty words total. " * 4, 2),  # ~200 words
        ]
    )
    def test_basic_and_edge_cases(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个包含中文字符的博客帖子。" * 10  # No spaces, should count as 1 word
        japanese_text = "これは日本語のテキストです。" * 10  # No spaces, should count as 1 word
        mixed_text = "word 这是一个测试 word"  # 3 words (2 English, 1 Chinese block)
        # Act & Assert
        assert get_reading_duration(chinese_text) == 1
        assert get_reading_duration(japanese_text) == 1
        assert get_reading_duration(mixed_text) == 1

    def test_multiple_spaces_and_newlines(self):
        # Arrange
        body = "word   word\nword\tword    word"
        # There are 5 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # Act
        result = get_reading_duration(body)
        # 10,000 / 200 = 50
        assert result == 50

    def test_minimum_duration_enforced(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    @pytest.mark.parametrize(
        "body,expected",
        [
            ("word " * 0, 1),
            ("word " * 199, 1),
            ("word " * 200, 1),
            ("word " * 201, 2),
        ]
    )
    def test_boundary_conditions(self, body, expected):
        assert get_reading_duration(body) == expected
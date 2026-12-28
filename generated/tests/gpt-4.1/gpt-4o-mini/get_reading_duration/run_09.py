# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # empty string
            ("    ", 1),  # whitespace only
            ("\n\t  \n", 1),  # whitespace with newlines/tabs
            ("word", 1),  # single word
            ("two words", 1),  # two words
            ("This is a simple blog post with about fifty words total.", 1),  # <200 words
            ("word " * 199, 1),  # 199 words
            ("word " * 200, 1),  # exactly 200 words
            ("word " * 201, 2),  # just over 200 words
            ("word " * 399, 2),  # 399 words
            ("word " * 400, 2),  # exactly 400 words
            ("word " * 401, 3),  # just over 400 words
            ("word " * 450, 3),  # 450 words
            ("word " * 600, 3),  # exactly 600 words
            ("word " * 601, 4),  # just over 600 words
        ]
    )
    def test_basic_and_boundary_cases(self, body, expected):
        # Arrange & Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个测试。" * 10  # No spaces, should count as 1 word
        japanese_text = "これはテストです。" * 10  # No spaces, should count as 1 word
        mixed_text = "word 这是一个测试。 word"  # 2 English words + 1 Chinese "word"
        # Act & Assert
        assert get_reading_duration(chinese_text) == 1
        assert get_reading_duration(japanese_text) == 1
        assert get_reading_duration(mixed_text) == 1

    def test_multiple_spaces_and_newlines(self):
        # Arrange
        body = "word   word\n\nword\tword    word"
        # 5 words, lots of whitespace
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_text_exact_multiple_of_reading_speed(self):
        # Arrange
        body = "word " * 600  # 600 words, should be 3 minutes
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    def test_long_text_not_exact_multiple(self):
        # Arrange
        body = "word " * 599  # 599 words, should be 3 minutes (ceiling division)
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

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
            ("word\nword\nword", 1),  # newlines as separators
            ("word\tword\tword", 1),  # tabs as separators
            ("word\n\tword  word", 1),  # mixed whitespace
        ]
    )
    def test_various_whitespace_separators(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 50  # 10,000 / 200 = 50
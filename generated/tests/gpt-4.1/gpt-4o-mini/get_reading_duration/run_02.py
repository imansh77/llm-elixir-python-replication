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
            ("This is a simple blog post with about fifty words total.", 1),  # short paragraph
            ("word " * 199, 1),  # just under 200 words
            ("word " * 200, 1),  # exactly 200 words
            ("word " * 201, 2),  # just over 200 words
            ("word " * 399, 2),  # just under 400 words
            ("word " * 400, 2),  # exactly 400 words
            ("word " * 401, 3),  # just over 400 words
            ("word " * 450, 3),  # example from spec
            ("word " * 600, 3),  # exactly 600 words
            ("word " * 601, 4),  # just over 600 words
        ]
    )
    def test_various_lengths(self, body, expected):
        # Arrange & Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_minimum_duration_for_empty_and_short_inputs(self):
        # Arrange
        bodies = ["", " ", "\n", "\t", "   \n\t  ", "word"]
        # Act & Assert
        for body in bodies:
            assert get_reading_duration(body) == 1

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个测试。"  # No spaces, should count as 1 word
        japanese_text = "これはテストです。"  # No spaces, should count as 1 word
        mixed_text = "word 这是一个测试。 word"  # 3 words
        # Act & Assert
        assert get_reading_duration(chinese_text) == 1
        assert get_reading_duration(japanese_text) == 1
        assert get_reading_duration(mixed_text) == 1

    def test_multiple_spaces_and_newlines(self):
        # Arrange
        body = "word   word\nword\tword    word"
        # 5 words, should be 1 minute
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 50  # 10,000 / 200 = 50

    def test_only_punctuation(self):
        # Arrange
        body = "!!! ??? ... ,,,"
        # Each punctuation is a word if separated by spaces
        # 3 tokens: "!!!", "???", "...", ",,,"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_mixed_content(self):
        # Arrange
        body = "Hello, world! 这是一个测试。word\nword\tword"
        # "Hello,", "world!", "这是一个测试。word", "word", "word" => 5 words
        # Actually, split() will split on whitespace, so "这是一个测试。word" is one word
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # Empty string
            ("    ", 1),  # Only whitespace
            ("\n\t  \n", 1),  # Only whitespace with newlines/tabs
            ("word", 1),  # Single word
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # Exactly 200 words, 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 450, 3),  # 450 words, 3 minutes
            ("word " * 600, 3),  # 600 words, exactly 3 minutes
            ("word " * 601, 4),  # 601 words, just over 3 minutes
        ]
    )
    def test_basic_word_counts(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_minimum_duration_for_empty_and_short_inputs(self):
        # Arrange
        cases = ["", " ", "\n", "\t", "   \n\t  "]
        # Act & Assert
        for case in cases:
            assert get_reading_duration(case) == 1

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
        # 5 words, lots of whitespace
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_text_exact_boundary(self):
        # Arrange
        body = "word " * 2000  # 2000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 10

    def test_long_text_just_over_boundary(self):
        # Arrange
        body = "word " * 2001  # 2001 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 11

    def test_paragraph_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test. Does punctuation affect word count?"
        # 11 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_realistic_paragraph(self):
        # Arrange
        body = (
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
            "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. "
            "Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat."
        )
        # 36 words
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
        assert result == 50
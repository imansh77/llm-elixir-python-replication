# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # Empty string
            ("    ", 1),  # Only whitespace
            ("\n\t", 1),  # Only whitespace characters
            ("word", 1),  # Single word
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # Exactly 200 words, 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 401, 3),  # 401 words, just over 2 minutes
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

    def test_paragraph_with_punctuation(self):
        # Arrange
        body = "Hello, world! This is a test. Does punctuation affect word count?"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1  # 11 words

    def test_multiple_spaces_and_newlines(self):
        # Arrange
        body = "word  \n\nword\t\tword   word"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1  # 4 words

    def test_non_latin_characters(self):
        # Arrange
        body = "你好 世界 你好 世界"  # 4 words if split by whitespace
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_non_latin_string(self):
        # Arrange
        body = ("你好 " * 250).strip()  # 250 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_mixed_content(self):
        # Arrange
        body = "Hello 你好 world 世界"  # 4 words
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

    def test_minimum_duration_enforced(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_trailing_and_leading_whitespace(self):
        # Arrange
        body = "   word word word   "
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
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1  # 47 words
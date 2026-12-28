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
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # Exactly 200 words, 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 401, 3),  # 401 words, just over 2 minutes
            ("word " * 450, 3),  # 450 words, 3 minutes
            ("word " * 600, 3),  # 600 words, exactly 3 minutes
            ("word " * 601, 4),  # 601 words, just over 3 minutes
            ("This is a simple blog post with about fifty words total " * 1, 1),  # ~12 words
            ("This is a simple blog post with about fifty words total " * 5, 2),  # ~60 words
        ]
    )
    def test_basic_and_edge_cases(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_non_latin_characters(self):
        # Arrange
        chinese_text = "这是一个测试。" * 50  # No spaces, should be counted as 1 word
        mixed_text = "这是一个测试。 test word"  # 2 English words + 1 Chinese "word"
        # Act & Assert
        assert get_reading_duration(chinese_text) == 1
        assert get_reading_duration(mixed_text) == 1

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word  " * 250  # Double spaces between words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 2

    def test_tabs_and_newlines(self):
        # Arrange
        body = "word\tword\nword word\n\nword\t\tword"
        # There are 6 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_text(self):
        # Arrange
        body = "word " * 1999  # 1999 words
        # 1999 / 200 = 9.995 -> 10
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 10

    def test_minimum_duration_enforced(self):
        # Arrange
        body = ""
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
        # 42 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
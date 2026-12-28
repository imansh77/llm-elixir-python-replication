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
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # exactly 200 words, 1 minute
            ("word " * 201, 2),  # just over 1 minute
            ("word " * 400, 2),  # exactly 2 minutes
            ("word " * 401, 3),  # just over 2 minutes
            ("word " * 450, 3),  # 450 words, 3 minutes
            ("word " * 600, 3),  # 600 words, 3 minutes
            ("word " * 601, 4),  # 601 words, 4 minutes
        ]
    )
    def test_basic_word_counts(self, body, expected):
        # Arrange is handled by parametrize
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_normal_paragraph(self):
        # Arrange
        body = (
            "This is a simple blog post with about fifty words total. "
            "It is meant to test the reading duration function. "
            "The function should return 1 minute for this short post, "
            "since it is well under the 200 word threshold."
        )
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_post(self):
        # Arrange
        body = "word " * 450
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 3

    @pytest.mark.parametrize(
        "body,expected",
        [
            ("你好 世界", 1),  # Chinese, 2 words by whitespace
            ("こんにちは 世界", 1),  # Japanese, 2 words by whitespace
            ("Привет мир", 1),  # Cyrillic, 2 words
            ("word 你好 word", 1),  # Mixed Latin and non-Latin
            ("你好 " * 201, 2),  # 201 Chinese tokens, 2 minutes
        ]
    )
    def test_non_latin_characters(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word   word    word\tword\nword"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1  # 5 words

    def test_minimum_duration_enforced(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

        # Arrange
        body = "   "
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

    def test_input_with_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word word word   "
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_input_with_only_newlines(self):
        # Arrange
        body = "\n\n\n"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1
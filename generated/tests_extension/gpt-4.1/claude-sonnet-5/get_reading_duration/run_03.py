# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # Empty string
            ("    ", 1),  # Whitespace only
            ("\n\t  \n", 1),  # Whitespace with newlines/tabs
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
        ]
    )
    def test_basic_word_counts(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_mixed_whitespace(self):
        # Arrange
        body = "word1\tword2\nword3  word4"
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_text(self):
        # Arrange
        body = "word " * 1999  # 1999 words
        # Act
        result = get_reading_duration(body)
        # 1999 / 200 = 9.995 => 10
        assert result == 10

    def test_non_latin_characters(self):
        # Arrange
        body = "你好 世界"  # 2 words (Chinese, whitespace separated)
        # Act
        result = get_reading_duration(body)
        # 2 words => 1 minute
        assert result == 1

    def test_non_latin_no_whitespace(self):
        # Arrange
        body = "你好世界"  # No whitespace, should be 1 word
        # Act
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_latin_and_non_latin(self):
        # Arrange
        body = "Hello 你好 world 世界"
        # 4 words
        result = get_reading_duration(body)
        assert result == 1

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "word1    word2\t\tword3\n\nword4"
        # 4 words
        result = get_reading_duration(body)
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 10000  # 10,000 words
        # 10000 / 200 = 50
        result = get_reading_duration(body)
        assert result == 50

    def test_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   word1 word2 word3   "
        # 3 words
        result = get_reading_duration(body)
        assert result == 1

    def test_only_newlines(self):
        # Arrange
        body = "\n\n\n"
        result = get_reading_duration(body)
        assert result == 1

    def test_tab_separated_words(self):
        # Arrange
        body = "word1\tword2\tword3"
        result = get_reading_duration(body)
        assert result == 1

    def test_unicode_whitespace(self):
        # Arrange
        body = "word1\u2003word2\u2009word3"  # em space, thin space
        result = get_reading_duration(body)
        assert result == 1
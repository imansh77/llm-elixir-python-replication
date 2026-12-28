# test_implementation.py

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
            ("word " * 200, 1),  # Exactly 200 words, exactly 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 450, 3),  # 450 words, 2.25 minutes, rounds up to 3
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
        cases = [
            "",
            " ",
            "\n",
            "\t",
            "   \n\t   ",
        ]
        # Act & Assert
        for case in cases:
            assert get_reading_duration(case) == 1

    def test_non_latin_characters(self):
        # Chinese (no spaces, should count as 1 word)
        chinese_text = "这是一个测试。"  # 1 token
        assert get_reading_duration(chinese_text) == 1

        # Chinese with spaces (should count as multiple words)
        chinese_with_spaces = "这 是 一 个 测 试。"  # 7 tokens
        assert get_reading_duration(chinese_with_spaces) == 1

        # Mixed Latin and non-Latin
        mixed = "Hello 世界"  # 2 tokens
        assert get_reading_duration(mixed) == 1

    def test_multiple_spaces_and_newlines(self):
        # Arrange
        body = "word  \n\nword\t\tword   word"
        # 4 words, lots of whitespace
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_long_text_exact_boundary(self):
        # 2000 words => 10 minutes
        body = "word " * 2000
        assert get_reading_duration(body) == 10

    def test_long_text_just_over_boundary(self):
        # 2001 words => 10.005 minutes, should round up to 11
        body = "word " * 2001
        assert get_reading_duration(body) == 11

    def test_leading_and_trailing_whitespace(self):
        body = "   word word word   "
        assert get_reading_duration(body) == 1

    def test_tab_and_newline_separated_words(self):
        body = "word1\tword2\nword3"
        assert get_reading_duration(body) == 1

    def test_large_input(self):
        # 100,000 words => 500 minutes
        body = "word " * 100_000
        assert get_reading_duration(body) == 500
"""
Test suite for get_reading_duration implementation.

The implementation under test is expected to be located in
'implementation.py' in the same directory as this test module.
"""

import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_normal_short_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_long_post_returns_expected_minutes(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_exactly_200_words_returns_one(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_two(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_two(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_401_words_returns_three(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3


class TestGetReadingDurationEdgeCases:
    """Edge case tests as specified in the requirements."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\t\n   \n") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_single_character_returns_one(self):
        assert get_reading_duration("a") == 1

    def test_two_words_returns_one(self):
        assert get_reading_duration("hello world") == 1


class TestGetReadingDurationWhitespaceHandling:
    """Tests to verify whitespace-splitting semantics."""

    def test_multiple_spaces_between_words_counted_correctly(self):
        text = "word1    word2     word3"
        # 3 words -> still less than 200 -> 1 minute
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   " + ("word " * 200) + "   "
        assert get_reading_duration(text) == 1

    def test_newline_separated_words_counted(self):
        text = "word\nword\nword\nword"
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_characters(self):
        text = "word\tword\nword word\r\nword"
        # 5 words
        assert get_reading_duration(text) == 1

    def test_excessive_whitespace_with_words_at_boundary(self):
        text = ("word " * 200) + " " * 50
        assert get_reading_duration(text) == 1


class TestGetReadingDurationNonLatinCharacters:
    """Tests involving non-latin character sets (e.g., Chinese text)."""

    def test_chinese_text_no_spaces_counts_as_one_word(self):
        text = "这是一个测试博客文章内容"
        # No whitespace, so entire string is one "word" via split()
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        text = "这是 一个 测试 博客 文章"
        # 5 whitespace-separated tokens
        assert get_reading_duration(text) == 1

    def test_mixed_latin_and_chinese_text(self):
        text = "Hello 世界 this is 测试"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationLargeInputs:
    """Tests for scaling behavior with very large inputs."""

    def test_1000_words_returns_five(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    def test_10000_words_returns_fifty(self):
        text = "word " * 10000
        assert get_reading_duration(text) == 50

    def test_199_words_returns_one(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_boundary_just_above_multiple_of_200(self):
        text = "word " * 601
        expected = math.ceil(601 / 200)
        assert get_reading_duration(text) == expected


class TestGetReadingDurationReturnType:
    """Tests to verify return type correctness."""

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("word " * 300)
        assert isinstance(result, int)

    def test_return_value_never_less_than_one(self):
        for text in ["", "  ", "a", "word " * 5]:
            assert get_reading_duration(text) >= 1


class TestGetReadingDurationParametrized:
    """Parametrized tests covering a range of word counts."""

    @pytest.mark.parametrize(
        "word_count,expected",
        [
            (0, 1),
            (1, 1),
            (50, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (600, 3),
            (601, 4),
            (800, 4),
            (1000, 5),
        ],
    )
    def test_word_count_to_duration_mapping(self, word_count, expected):
        text = "word " * word_count
        assert get_reading_duration(text) == expected

    @pytest.mark.parametrize(
        "text",
        [
            "",
            " ",
            "\t",
            "\n",
            "   \t\n  ",
        ],
    )
    def test_whitespace_variants_return_one(self, text):
        assert get_reading_duration(text) == 1


class TestGetReadingDurationSpecialCharacters:
    """Tests involving punctuation and special characters."""

    def test_punctuation_heavy_text(self):
        text = "Hello, world! This... is a test; of punctuation: handling."
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "123 456 789 " * 100
        # 300 "words"
        assert get_reading_duration(text) == 2

    def test_special_symbols(self):
        text = "@#$% ^&*() {}[] " * 50
        assert get_reading_duration(text) == 1

    def test_unicode_emoji_text(self):
        text = "😀 😃 😄 😁 " * 60
        assert get_reading_duration(text) == 2
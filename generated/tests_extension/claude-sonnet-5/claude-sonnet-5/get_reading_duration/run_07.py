"""Comprehensive pytest test cases for get_reading_duration."""

import math

import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_short_normal_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_exactly_200_words_returns_one(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_two(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_two(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_450_words_returns_three(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_600_words_returns_three(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_four(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4


class TestGetReadingDurationEdgeCases:
    """Edge cases explicitly called out in the specification."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_single_space_returns_one(self):
        assert get_reading_duration(" ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\t\n") == 1

    def test_mixed_whitespace_returns_one(self):
        assert get_reading_duration("   \t  \n  \r  ") == 1


class TestGetReadingDurationWhitespaceHandling:
    """Tests for whitespace-based tokenization behavior."""

    def test_multiple_spaces_between_words(self):
        text = "word " * 200  # 200 words with trailing space
        assert get_reading_duration(text) == 1

    def test_words_separated_by_newlines(self):
        text = "\n".join(["word"] * 250)
        assert get_reading_duration(text) == 2

    def test_words_separated_by_tabs(self):
        text = "\t".join(["word"] * 250)
        assert get_reading_duration(text) == 2

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   " + "word " * 200 + "   "
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_separators(self):
        text = "word\tword\nword word    word"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationNonLatinCharacters:
    """Tests involving non-latin characters and word counting quirks."""

    def test_chinese_text_no_spaces_counts_as_one_word(self):
        # Chinese text without spaces is treated as a single "word".
        text = "这是一个测试博客文章的内容"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces_counts_tokens(self):
        text = " ".join(["测试"] * 250)
        assert get_reading_duration(text) == 2

    def test_mixed_latin_and_non_latin_text(self):
        text = "hello 世界 " * 100
        # 200 whitespace-separated tokens
        assert get_reading_duration(text) == 1

    def test_emoji_and_symbols_as_words(self):
        text = "😀 😃 😄 😁 " * 60  # 240 tokens
        assert get_reading_duration(text) == 2


class TestGetReadingDurationReturnType:
    """Tests to ensure return type correctness."""

    def test_return_type_is_int_for_empty(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    def test_return_value_never_less_than_one(self):
        for text in ["", " ", "word", "word " * 199]:
            assert get_reading_duration(text) >= 1


class TestGetReadingDurationLargeInputs:
    """Tests with large word counts to verify scaling behavior."""

    def test_very_large_word_count(self):
        word_count = 1_000_000
        text = "word " * word_count
        expected = math.ceil(word_count / 200)
        assert get_reading_duration(text) == expected

    def test_boundary_just_below_multiple_of_200(self):
        text = "word " * 399
        assert get_reading_duration(text) == 2

    def test_boundary_exactly_multiple_of_200(self):
        text = "word " * 800
        assert get_reading_duration(text) == 4

    def test_boundary_just_above_multiple_of_200(self):
        text = "word " * 801
        assert get_reading_duration(text) == 5


class TestGetReadingDurationParametrized:
    """Parametrized tests covering a range of word counts."""

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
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
            (599, 3),
            (600, 3),
            (601, 4),
            (1000, 5),
        ],
    )
    def test_word_count_to_minutes(self, word_count, expected_minutes):
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes
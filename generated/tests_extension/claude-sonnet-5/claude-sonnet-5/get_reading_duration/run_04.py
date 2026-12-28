"""Comprehensive pytest test suite for get_reading_duration."""

import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_short_normal_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_long_post_returns_expected_minutes(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_exact_200_words_returns_one(self):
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
    """Edge cases including empty and whitespace-only inputs."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\t\n   ") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_two_words_returns_one(self):
        assert get_reading_duration("hello world") == 1

    def test_none_like_zero_words_string(self):
        # A string composed solely of spaces should behave like empty
        assert get_reading_duration(" " * 100) == 1


class TestGetReadingDurationWhitespaceHandling:
    """Tests focusing on various whitespace scenarios."""

    def test_multiple_spaces_between_words_counted_correctly(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   " + ("word " * 200) + "   "
        assert get_reading_duration(text) == 1

    def test_newlines_as_word_separators(self):
        text = "\n".join(["word"] * 200)
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_separators(self):
        text = "word\tword\nword word\r\nword"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationNonLatin:
    """Tests for non-latin character handling as noted in edge cases."""

    def test_chinese_text_without_spaces_counts_as_one_word(self):
        # Chinese text without whitespace is treated as a single "word"
        text = "这是一个测试博客文章的内容用于测试阅读时间估算功能"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        text = " ".join(["测试"] * 250)
        assert get_reading_duration(text) == 2

    def test_mixed_latin_and_non_latin_text(self):
        text = "hello 世界 " * 250
        assert get_reading_duration(text) == 2


class TestGetReadingDurationRounding:
    """Tests to verify correct rounding (ceiling) behavior."""

    def test_199_words_rounds_up_to_one(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_1_word_over_multiple_of_200_rounds_up(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_exact_multiple_of_200_no_extra_minute(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_rounding_uses_math_ceil_behavior(self):
        word_count = 205
        text = "word " * word_count
        expected = math.ceil(word_count / 200)
        assert get_reading_duration(text) == expected


class TestGetReadingDurationReturnType:
    """Tests to confirm return type correctness."""

    def test_return_type_is_int_for_normal_input(self):
        result = get_reading_duration("word " * 500)
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_input(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_value_never_less_than_one(self):
        for text in ["", " ", "\n", "\t", "word"]:
            assert get_reading_duration(text) >= 1


class TestGetReadingDurationLargeInputs:
    """Tests with very large inputs to ensure scalability."""

    def test_very_large_word_count(self):
        word_count = 1_000_000
        text = "word " * word_count
        expected = math.ceil(word_count / 200)
        assert get_reading_duration(text) == expected

    def test_large_single_long_word(self):
        # A single very long "word" with no spaces counts as 1 word
        text = "a" * 10000
        assert get_reading_duration(text) == 1


class TestGetReadingDurationParametrized:
    """Parametrized tests covering various word counts and expected outputs."""

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (0, 1),
            (1, 1),
            (100, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (600, 3),
            (601, 4),
            (1000, 5),
        ],
    )
    def test_word_count_to_minutes_mapping(self, word_count, expected_minutes):
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes
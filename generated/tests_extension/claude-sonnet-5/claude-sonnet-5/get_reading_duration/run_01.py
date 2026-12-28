"""Comprehensive pytest test cases for get_reading_duration."""

import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path and example-based tests."""

    def test_normal_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_long_post_450_words_returns_three(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_empty_body_returns_one(self):
        assert get_reading_duration("") == 1


class TestGetReadingDurationEdgeCases:
    """Edge cases involving whitespace and minimal content."""

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\n\t   ") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_single_character_returns_one(self):
        assert get_reading_duration("a") == 1

    def test_none_like_string_of_spaces_returns_one(self):
        assert get_reading_duration(" ") == 1


class TestGetReadingDurationWordCountBoundaries:
    """Tests exercising the word-count / minute rounding boundaries."""

    def test_exactly_200_words_returns_one(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_two(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_exactly_400_words_returns_two(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_401_words_returns_three(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_199_words_returns_one(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_exactly_600_words_returns_three(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_four(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4


class TestGetReadingDurationWhitespaceHandling:
    """Tests verifying whitespace-splitting behavior."""

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_newlines_between_words(self):
        text = "word1\nword2\nword3\nword4"
        assert get_reading_duration(text) == 1

    def test_tabs_between_words(self):
        text = "word1\tword2\tword3"
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_characters(self):
        text = "word1 \t word2 \n word3 \r\n word4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1


class TestGetReadingDurationNonLatinCharacters:
    """Tests for non-latin character handling (whitespace-split based counting)."""

    def test_chinese_text_no_spaces_counts_as_one_word(self):
        text = "这是一个测试博客文章"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        text = "这是 一个 测试 博客 文章 " * 50
        # 250 space separated tokens => 250/200 = 1.25 -> ceil = 2
        assert get_reading_duration(text) == 2

    def test_mixed_latin_and_non_latin_text(self):
        text = "Hello 世界 this is 测试 text"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationTypeAndReturnValue:
    """Tests confirming return type and value correctness."""

    def test_return_type_is_int(self):
        result = get_reading_duration("some words here")
        assert isinstance(result, int)

    def test_return_value_minimum_is_one(self):
        assert get_reading_duration("") >= 1
        assert get_reading_duration("   ") >= 1
        assert get_reading_duration("word") >= 1

    def test_large_input_scales_correctly(self):
        text = "word " * 20000
        # 20000 / 200 = 100
        assert get_reading_duration(text) == 100

    def test_large_input_with_remainder_rounds_up(self):
        text = "word " * 20001
        # 20001 / 200 = 100.005 -> ceil = 101
        assert get_reading_duration(text) == 101


class TestGetReadingDurationSpecialCharacters:
    """Tests involving punctuation and special characters mixed with words."""

    def test_punctuation_attached_to_words_still_counted(self):
        text = "Hello, world! This is a test."
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "123 456 789 " * 100
        # 300 tokens -> 300/200 = 1.5 -> ceil = 2
        assert get_reading_duration(text) == 2

    def test_emojis_as_words(self):
        text = "😀 😃 😄 😁 😆" * 50
        # Note: no spaces between repeated groups, so word count depends on split behavior.
        # This test simply ensures no exception occurs and result is a positive int.
        result = get_reading_duration(text)
        assert isinstance(result, int)
        assert result >= 1


class TestGetReadingDurationParametrized:
    """Parametrized tests to cover a range of word counts and expected minutes."""

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (0, 1),
            (1, 1),
            (100, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (1000, 5),
            (1001, 6),
        ],
    )
    def test_word_count_to_minutes_mapping(self, word_count, expected_minutes):
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes
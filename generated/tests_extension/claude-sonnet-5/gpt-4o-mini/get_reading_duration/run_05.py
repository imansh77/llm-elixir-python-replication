"""
Test suite for get_reading_duration function.

Tests are based on the specification:
- Estimates reading time in minutes based on word count.
- Assumes 200 words per minute reading speed.
- Uses whitespace splitting to count words.
- Always returns at least 1 minute.
- Uses ceiling division for rounding up.
"""

import pytest
from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy path tests for get_reading_duration."""

    def test_normal_short_paragraph(self):
        text = "This is a simple blog post with about fifty words total ..."
        result = get_reading_duration(text)
        assert result == 1

    def test_long_post_450_words(self):
        text = "word " * 450
        result = get_reading_duration(text)
        assert result == 3

    def test_exactly_200_words(self):
        text = "word " * 200
        result = get_reading_duration(text)
        assert result == 1

    def test_exactly_201_words(self):
        text = "word " * 201
        result = get_reading_duration(text)
        assert result == 2

    def test_exactly_400_words(self):
        text = "word " * 400
        result = get_reading_duration(text)
        assert result == 2

    def test_exactly_401_words(self):
        text = "word " * 401
        result = get_reading_duration(text)
        assert result == 3


class TestGetReadingDurationEdgeCases:
    """Edge case tests for empty and whitespace-only inputs."""

    def test_empty_string(self):
        result = get_reading_duration("")
        assert result == 1

    def test_whitespace_only_spaces(self):
        result = get_reading_duration("    ")
        assert result == 1

    def test_whitespace_only_tabs(self):
        result = get_reading_duration("\t\t\t")
        assert result == 1

    def test_whitespace_only_newlines(self):
        result = get_reading_duration("\n\n\n")
        assert result == 1

    def test_whitespace_mixed(self):
        result = get_reading_duration("  \t \n  \t\n  ")
        assert result == 1

    def test_single_word(self):
        result = get_reading_duration("hello")
        assert result == 1

    def test_two_words(self):
        result = get_reading_duration("hello world")
        assert result == 1


class TestGetReadingDurationWordCounting:
    """Tests focusing on how words are counted via whitespace splitting."""

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        result = get_reading_duration(text)
        assert result == 1

    def test_newlines_as_separators(self):
        text = "\n".join(["word"] * 200)
        result = get_reading_duration(text)
        assert result == 1

    def test_tabs_as_separators(self):
        text = "\t".join(["word"] * 201)
        result = get_reading_duration(text)
        assert result == 2

    def test_leading_and_trailing_whitespace(self):
        text = "   " + "word " * 200 + "   "
        result = get_reading_duration(text)
        assert result == 1

    def test_mixed_whitespace_separators(self):
        text = "word1\tword2\nword3 word4\r\nword5"
        result = get_reading_duration(text)
        assert result == 1


class TestGetReadingDurationNonLatinCharacters:
    """Tests involving non-latin characters like Chinese text."""

    def test_chinese_text_no_spaces(self):
        # Chinese text without spaces is counted as a single "word"
        text = "这是一个测试博客文章的内容"
        result = get_reading_duration(text)
        assert result == 1

    def test_chinese_text_with_spaces(self):
        text = "这是 一个 测试 博客 文章 的 内容"
        result = get_reading_duration(text)
        assert result == 1

    def test_mixed_chinese_and_english(self):
        text = "This is 测试 mixed content 的内容 example"
        result = get_reading_duration(text)
        assert result == 1

    def test_large_chinese_text_with_spaces(self):
        text = "词 " * 450
        result = get_reading_duration(text)
        assert result == 3


class TestGetReadingDurationLargeInputs:
    """Tests for very large inputs to ensure scalability and correctness."""

    def test_very_large_word_count(self):
        text = "word " * 10000
        result = get_reading_duration(text)
        assert result == 50

    def test_word_count_just_below_multiple(self):
        text = "word " * 599
        result = get_reading_duration(text)
        assert result == 3

    def test_word_count_at_multiple_boundary(self):
        text = "word " * 600
        result = get_reading_duration(text)
        assert result == 3

    def test_word_count_just_above_multiple(self):
        text = "word " * 601
        result = get_reading_duration(text)
        assert result == 4


class TestGetReadingDurationReturnType:
    """Tests to verify the return type is always an integer."""

    def test_return_type_is_int_for_empty(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("word " * 100)
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_text(self):
        result = get_reading_duration("word " * 100000)
        assert isinstance(result, int)


class TestGetReadingDurationMinimumValue:
    """Tests to ensure the minimum return value is always 1."""

    def test_minimum_value_never_zero(self):
        assert get_reading_duration("") >= 1
        assert get_reading_duration(" ") >= 1
        assert get_reading_duration("word") >= 1

    def test_single_character_input(self):
        result = get_reading_duration("a")
        assert result == 1

    def test_result_never_negative(self):
        for text in ["", " ", "word", "word " * 50, "word " * 1000]:
            assert get_reading_duration(text) > 0


class TestGetReadingDurationSpecialCharacters:
    """Tests involving punctuation and special characters."""

    def test_text_with_punctuation(self):
        text = "Hello, world! This is a test. Isn't it great?"
        result = get_reading_duration(text)
        assert result == 1

    def test_text_with_numbers(self):
        text = "There are 123 apples and 456 oranges in the basket 789"
        result = get_reading_duration(text)
        assert result == 1

    def test_text_with_symbols(self):
        text = "@user #hashtag $100 %percent &more *asterisk"
        result = get_reading_duration(text)
        assert result == 1

    def test_text_with_urls(self):
        text = "Visit https://example.com for more info " * 50
        result = get_reading_duration(text)
        assert result >= 1
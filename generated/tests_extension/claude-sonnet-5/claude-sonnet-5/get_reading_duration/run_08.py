"""Comprehensive pytest tests for get_reading_duration function."""

import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasics:
    """Basic happy-path scenarios for get_reading_duration."""

    def test_normal_paragraph_returns_one_minute(self):
        body = "This is a simple blog post with about fifty words total ..."
        result = get_reading_duration(body)
        assert result == 1

    def test_long_post_returns_three_minutes(self):
        body = "word " * 450
        result = get_reading_duration(body)
        assert result == 3

    def test_empty_string_returns_one(self):
        body = ""
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationEdgeCases:
    """Edge cases involving whitespace and minimal content."""

    def test_only_whitespace_returns_one(self):
        body = "    "
        result = get_reading_duration(body)
        assert result == 1

    def test_only_tabs_and_newlines_returns_one(self):
        body = "\t\t\n\n   \n"
        result = get_reading_duration(body)
        assert result == 1

    def test_single_word_returns_one(self):
        body = "hello"
        result = get_reading_duration(body)
        assert result == 1

    def test_single_character_returns_one(self):
        body = "a"
        result = get_reading_duration(body)
        assert result == 1

    def test_exactly_200_words_returns_one(self):
        body = "word " * 200
        result = get_reading_duration(body)
        assert result == 1

    def test_201_words_returns_two(self):
        body = "word " * 201
        result = get_reading_duration(body)
        assert result == 2

    def test_exactly_400_words_returns_two(self):
        body = "word " * 400
        result = get_reading_duration(body)
        assert result == 2

    def test_401_words_returns_three(self):
        body = "word " * 401
        result = get_reading_duration(body)
        assert result == 3


class TestGetReadingDurationScaling:
    """Tests to validate scaling of duration with word count."""

    @pytest.mark.parametrize(
        "word_count, expected_minutes",
        [
            (1, 1),
            (100, 1),
            (199, 1),
            (200, 1),
            (250, 2),
            (600, 3),
            (1000, 5),
            (2000, 10),
            (10000, 50),
        ],
    )
    def test_various_word_counts(self, word_count, expected_minutes):
        body = "word " * word_count
        result = get_reading_duration(body)
        assert result == expected_minutes

    def test_minutes_increase_with_more_words(self):
        short_body = "word " * 50
        long_body = "word " * 5000
        short_result = get_reading_duration(short_body)
        long_result = get_reading_duration(long_body)
        assert long_result > short_result


class TestGetReadingDurationWhitespaceHandling:
    """Tests focused on whitespace splitting behavior."""

    def test_multiple_spaces_between_words_counted_once(self):
        body = "word1     word2     word3"
        result = get_reading_duration(body)
        assert result == 1

    def test_newlines_as_separators(self):
        body = "word1\nword2\nword3\nword4"
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_whitespace_separators(self):
        body = "word1\tword2\nword3   word4\r\nword5"
        result = get_reading_duration(body)
        assert result == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        body = "   word1 word2 word3   "
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationNonLatinCharacters:
    """Tests for non-latin character handling via whitespace splitting."""

    def test_chinese_text_without_spaces_counts_as_one_word(self):
        body = "这是一个测试博客文章的内容"
        result = get_reading_duration(body)
        assert result == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        body = "这是 一个 测试 博客 文章 的 内容"
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_latin_and_non_latin_text(self):
        body = "Hello 世界 this is a test 你好"
        result = get_reading_duration(body)
        assert result == 1

    def test_emoji_and_special_characters(self):
        body = "😀 😃 😄 😁 test words here"
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationReturnType:
    """Tests verifying the return type is always an integer."""

    def test_return_type_is_int_for_normal_input(self):
        body = "some words here"
        result = get_reading_duration(body)
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_input(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_input(self):
        body = "word " * 1000
        result = get_reading_duration(body)
        assert isinstance(result, int)

    def test_return_value_never_less_than_one(self):
        test_cases = ["", "   ", "\n\n\n", "\t", "a", "word " * 5000]
        for body in test_cases:
            result = get_reading_duration(body)
            assert result >= 1


class TestGetReadingDurationPunctuationAndSymbols:
    """Tests involving punctuation-heavy content."""

    def test_punctuation_only_string(self):
        body = "!!! ??? ... ,,, ;;;"
        result = get_reading_duration(body)
        assert result == 1

    def test_words_with_punctuation_attached(self):
        body = "Hello, world! This is a test-sentence; with punctuation."
        result = get_reading_duration(body)
        assert result == 1

    def test_numbers_as_words(self):
        body = "123 456 789 " * 100
        result = get_reading_duration(body)
        assert result == 2
"""
Comprehensive pytest test cases for get_reading_duration function.

Implementation under test is located in implementation.py
"""

import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic functionality tests for get_reading_duration."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_short_sentence_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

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
    """Edge case tests for get_reading_duration."""

    def test_none_like_empty_string(self):
        assert get_reading_duration("") == 1

    def test_only_newlines(self):
        assert get_reading_duration("\n\n\n") == 1

    def test_only_tabs(self):
        assert get_reading_duration("\t\t\t") == 1

    def test_mixed_whitespace(self):
        assert get_reading_duration(" \n \t \n ") == 1

    def test_single_character(self):
        assert get_reading_duration("a") == 1

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_newline_separated_words(self):
        text = "word1\nword2\nword3\nword4"
        assert get_reading_duration(text) == 1

    def test_tab_separated_words(self):
        text = "word1\tword2\tword3\tword4"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationNonLatin:
    """Tests involving non-latin characters."""

    def test_chinese_text_single_token(self):
        # Chinese text without spaces is treated as one "word" via whitespace split
        text = "这是一个测试博客文章的内容"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces(self):
        text = "这 是 一 个 测 试" * 50
        # Even with many tokens repeated, still small enough for 1 minute normally,
        # but let's verify it's calculated based on whitespace split count.
        word_count = len(text.split())
        expected = max(1, -(-word_count // 200))
        assert get_reading_duration(text) == expected

    def test_mixed_latin_and_non_latin(self):
        text = "Hello 世界 this is a test 测试"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationBoundary:
    """Boundary and rounding behavior tests."""

    def test_word_count_199_returns_one(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_word_count_200_returns_one(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_word_count_201_returns_two(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_word_count_399_returns_two(self):
        text = "word " * 399
        assert get_reading_duration(text) == 2

    def test_word_count_400_returns_two(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_word_count_401_returns_three(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (0, 1),
            (1, 1),
            (100, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (300, 2),
            (400, 2),
            (401, 3),
            (500, 3),
            (600, 3),
            (601, 4),
            (800, 4),
            (1000, 5),
            (1001, 6),
        ],
    )
    def test_parametrized_word_counts(self, word_count, expected_minutes):
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes


class TestGetReadingDurationLargeInputs:
    """Tests with very large inputs."""

    def test_very_large_word_count(self):
        text = "word " * 20000
        assert get_reading_duration(text) == 100

    def test_extremely_large_word_count(self):
        text = "word " * 1_000_000
        assert get_reading_duration(text) == 5000

    def test_large_text_with_varied_word_lengths(self):
        words = [f"word{i}" for i in range(10000)]
        text = " ".join(words)
        assert get_reading_duration(text) == 50


class TestGetReadingDurationReturnType:
    """Tests that verify the return type is always an int."""

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("word " * 250)
        assert isinstance(result, int)

    def test_return_value_is_never_less_than_one(self):
        for word_count in [0, 1, 5, 50, 199]:
            text = "word " * word_count
            assert get_reading_duration(text) >= 1


class TestGetReadingDurationSpecialCharacters:
    """Tests involving punctuation and special characters."""

    def test_text_with_punctuation(self):
        text = "Hello, world! This is a test. Isn't it great?"
        assert get_reading_duration(text) == 1

    def test_text_with_numbers(self):
        text = "There are 123 apples and 456 oranges in the basket."
        assert get_reading_duration(text) == 1

    def test_text_with_symbols(self):
        text = "Price: $100.00 & 50% off! @user #hashtag"
        assert get_reading_duration(text) == 1

    def test_text_with_only_punctuation(self):
        text = "!!! ??? ... ,,, ;;;"
        assert get_reading_duration(text) == 1

    def test_text_with_urls(self):
        text = "Visit https://example.com for more info " * 50
        word_count = len(text.split())
        expected = max(1, -(-word_count // 200))
        assert get_reading_duration(text) == expected
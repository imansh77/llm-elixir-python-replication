"""
Tests for get_reading_duration implementation.
"""
import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_normal_paragraph_returns_one_minute(self):
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_long_post_returns_three_minutes(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_exactly_200_words_returns_one_minute(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_returns_two_minutes(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_returns_two_minutes(self):
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_401_words_returns_three_minutes(self):
        body = "word " * 401
        assert get_reading_duration(body) == 3

    def test_1000_words_returns_five_minutes(self):
        body = "word " * 1000
        assert get_reading_duration(body) == 5


class TestGetReadingDurationEdgeCases:
    """Edge cases explicitly defined in the specification."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_single_tab_and_newline_whitespace_returns_one(self):
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_few_words_returns_one(self):
        assert get_reading_duration("hello world foo bar") == 1

    def test_non_latin_characters_chinese_text(self):
        # Whitespace splitting may not accurately count Chinese words,
        # but function should still return an integer >= 1.
        body = "这是一个测试句子用于检查中文字符的处理情况"
        result = get_reading_duration(body)
        assert isinstance(result, int)
        assert result >= 1

    def test_non_latin_characters_with_spaces(self):
        body = "你好 世界 " * 300
        result = get_reading_duration(body)
        assert isinstance(result, int)
        assert result >= 1


class TestGetReadingDurationWhitespaceHandling:
    """Tests to verify whitespace-based word splitting behavior."""

    def test_multiple_spaces_between_words(self):
        body = "word1     word2     word3"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace(self):
        body = "   word1 word2 word3   "
        assert get_reading_duration(body) == 1

    def test_newlines_as_separators(self):
        body = "word1\nword2\nword3\nword4"
        assert get_reading_duration(body) == 1

    def test_tabs_as_separators(self):
        body = "word1\tword2\tword3"
        assert get_reading_duration(body) == 1

    def test_mixed_whitespace_separators(self):
        body = "word1 \t word2 \n word3 \r\n word4"
        assert get_reading_duration(body) == 1


class TestGetReadingDurationBoundaryValues:
    """Tests around boundary conditions for rounding behavior."""

    def test_199_words_returns_one_minute(self):
        body = "word " * 199
        assert get_reading_duration(body) == 1

    def test_200_words_exact_boundary(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_one_word_over_boundary(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_599_words_returns_three_minutes(self):
        body = "word " * 599
        assert get_reading_duration(body) == 3

    def test_600_words_returns_three_minutes(self):
        body = "word " * 600
        assert get_reading_duration(body) == 3

    def test_601_words_returns_four_minutes(self):
        body = "word " * 601
        assert get_reading_duration(body) == 4


class TestGetReadingDurationReturnType:
    """Ensures the function always returns an integer."""

    def test_return_type_is_int_for_empty_string(self):
        assert isinstance(get_reading_duration(""), int)

    def test_return_type_is_int_for_normal_text(self):
        assert isinstance(get_reading_duration("hello world"), int)

    def test_return_type_is_int_for_long_text(self):
        assert isinstance(get_reading_duration("word " * 1000), int)

    def test_minimum_value_is_never_less_than_one(self):
        test_cases = ["", " ", "\n", "\t", "word"]
        for case in test_cases:
            assert get_reading_duration(case) >= 1


class TestGetReadingDurationSpecialCharacters:
    """Tests with punctuation and special characters."""

    def test_text_with_punctuation(self):
        body = "Hello, world! This is a test. Isn't it great?"
        result = get_reading_duration(body)
        assert isinstance(result, int)
        assert result == 1

    def test_text_with_numbers(self):
        body = "There are 123 apples and 456 oranges in the basket."
        result = get_reading_duration(body)
        assert result == 1

    def test_text_with_special_symbols(self):
        body = "@#$%^&* () _+ word1 word2 word3"
        result = get_reading_duration(body)
        assert result == 1

    def test_text_with_urls(self):
        body = "Check out https://example.com for more info " * 50
        result = get_reading_duration(body)
        assert isinstance(result, int)
        assert result >= 1


class TestGetReadingDurationLargeInputs:
    """Tests with very large inputs for performance and correctness."""

    def test_very_large_word_count(self):
        body = "word " * 20000
        result = get_reading_duration(body)
        assert result == 100

    def test_extremely_large_word_count(self):
        body = "word " * 1000000
        result = get_reading_duration(body)
        assert result == 5000


class TestGetReadingDurationParametrized:
    """Parametrized tests covering a range of scenarios."""

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (0, 1),
            (1, 1),
            (50, 1),
            (100, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (300, 2),
            (400, 2),
            (401, 3),
            (450, 3),
            (600, 3),
            (601, 4),
            (800, 4),
            (1000, 5),
        ],
    )
    def test_word_count_to_minutes_mapping(self, word_count, expected_minutes):
        body = "word " * word_count
        assert get_reading_duration(body) == expected_minutes

    @pytest.mark.parametrize(
        "body",
        [
            "",
            " ",
            "   ",
            "\t",
            "\n",
            "\r\n",
            "     \t\n   ",
        ],
    )
    def test_various_empty_or_whitespace_inputs_return_one(self, body):
        assert get_reading_duration(body) == 1
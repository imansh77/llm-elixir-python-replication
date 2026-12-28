"""Comprehensive pytest test cases for get_reading_duration function."""

import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Tests for basic and typical usage of get_reading_duration."""

    def test_normal_paragraph_returns_one_minute(self):
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_long_post_returns_three_minutes(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_exactly_200_words_returns_one_minute(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_exactly_201_words_returns_two_minutes(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_exactly_400_words_returns_two_minutes(self):
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_exactly_401_words_returns_three_minutes(self):
        body = "word " * 401
        assert get_reading_duration(body) == 3

    def test_single_word_returns_one_minute(self):
        assert get_reading_duration("hello") == 1


class TestGetReadingDurationEdgeCases:
    """Tests for edge cases as described in the specification."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\t\n") == 1

    def test_mixed_whitespace_only_returns_one(self):
        assert get_reading_duration("   \t \n  \n\t ") == 1

    def test_single_space_returns_one(self):
        assert get_reading_duration(" ") == 1


class TestGetReadingDurationWhitespaceHandling:
    """Tests to verify correct whitespace-based word splitting."""

    def test_multiple_spaces_between_words(self):
        body = "word1     word2     word3"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace(self):
        body = "   word1 word2 word3   "
        assert get_reading_duration(body) == 1

    def test_newlines_between_words(self):
        body = "word1\nword2\nword3\nword4"
        assert get_reading_duration(body) == 1

    def test_tabs_between_words(self):
        body = "word1\tword2\tword3"
        assert get_reading_duration(body) == 1

    def test_mixed_whitespace_between_words(self):
        body = "word1 \t word2 \n word3"
        assert get_reading_duration(body) == 1


class TestGetReadingDurationNonLatinCharacters:
    """Tests involving non-latin characters and unusual token structures."""

    def test_chinese_text_without_spaces(self):
        # Chinese text without spaces is treated as a single "word".
        body = "这是一个测试博客文章内容"
        assert get_reading_duration(body) == 1

    def test_chinese_text_with_spaces(self):
        body = "这是 一个 测试 博客 文章 内容"
        assert get_reading_duration(body) == 1

    def test_mixed_latin_and_non_latin_text(self):
        body = "This is a test 这是一个测试 with mixed content"
        assert get_reading_duration(body) == 1

    def test_emoji_and_special_characters(self):
        body = "😀 😃 😄 😁 🎉 🚀 💻 📚"
        assert get_reading_duration(body) == 1


class TestGetReadingDurationLargeInputs:
    """Tests for large word counts and boundary conditions."""

    def test_very_large_word_count(self):
        body = "word " * 10000
        expected = 50  # 10000 / 200 = 50 exactly
        assert get_reading_duration(body) == expected

    def test_large_word_count_with_remainder(self):
        body = "word " * 10001
        expected = 51  # ceil(10001 / 200) = 51
        assert get_reading_duration(body) == expected

    def test_million_words(self):
        body = "word " * 1_000_000
        expected = 5000  # 1,000,000 / 200 = 5000
        assert get_reading_duration(body) == expected


class TestGetReadingDurationReturnType:
    """Tests to ensure the return type is always an integer."""

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("some normal text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)


class TestGetReadingDurationMinimumValue:
    """Tests ensuring the minimum return value is always 1."""

    def test_minimum_is_one_for_any_nonempty_short_text(self):
        assert get_reading_duration("a") == 1

    def test_minimum_is_one_for_few_words(self):
        assert get_reading_duration("one two three four five") == 1

    def test_result_never_less_than_one(self):
        test_cases = ["", " ", "\n", "\t", "word", "a b c"]
        for case in test_cases:
            assert get_reading_duration(case) >= 1


class TestGetReadingDurationPunctuation:
    """Tests involving punctuation in the text."""

    def test_text_with_punctuation(self):
        body = "Hello, world! This is a test. Isn't it great?"
        assert get_reading_duration(body) == 1

    def test_text_with_only_punctuation(self):
        body = "!!! ??? ... ,,,"
        assert get_reading_duration(body) == 1

    def test_hyphenated_words(self):
        body = "well-known state-of-the-art multi-purpose"
        assert get_reading_duration(body) == 1


class TestGetReadingDurationNumbers:
    """Tests involving numeric content."""

    def test_text_with_numbers(self):
        body = "There are 123 apples and 456 oranges in 789 baskets"
        assert get_reading_duration(body) == 1

    def test_numbers_only(self):
        body = "1 2 3 4 5 6 7 8 9 10"
        assert get_reading_duration(body) == 1


@pytest.mark.parametrize(
    "word_count,expected_minutes",
    [
        (1, 1),
        (100, 1),
        (199, 1),
        (200, 1),
        (201, 2),
        (300, 2),
        (400, 2),
        (401, 3),
        (600, 3),
        (601, 4),
        (800, 4),
        (1000, 5),
    ],
)
def test_get_reading_duration_parametrized(word_count, expected_minutes):
    """Parametrized tests covering various word count boundaries."""
    body = "word " * word_count
    assert get_reading_duration(body) == expected_minutes


@pytest.mark.parametrize(
    "body",
    [
        "",
        " ",
        "  ",
        "\t",
        "\n",
        "\t\n\t",
        "   \n   \t   ",
    ],
)
def test_get_reading_duration_empty_or_whitespace_inputs(body):
    """Parametrized tests for various empty/whitespace-only inputs."""
    assert get_reading_duration(body) == 1
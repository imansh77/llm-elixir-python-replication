"""
Comprehensive pytest test suite for get_reading_duration function.

Implementation under test is located in 'implementation.py'.
"""

import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path and simple scenarios."""

    def test_empty_string_returns_one(self):
        # AAA: Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_short_sentence_returns_one(self):
        body = "This is a simple blog post with about fifty words total ..."
        result = get_reading_duration(body)
        assert result == 1

    def test_single_word_returns_one(self):
        body = "hello"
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

    def test_400_words_returns_two(self):
        body = "word " * 400
        result = get_reading_duration(body)
        assert result == 2

    def test_401_words_returns_three(self):
        body = "word " * 401
        result = get_reading_duration(body)
        assert result == 3

    def test_450_words_returns_three(self):
        body = "word " * 450
        result = get_reading_duration(body)
        assert result == 3

    def test_600_words_returns_three(self):
        body = "word " * 600
        result = get_reading_duration(body)
        assert result == 3

    def test_601_words_returns_four(self):
        body = "word " * 601
        result = get_reading_duration(body)
        assert result == 4


class TestGetReadingDurationWhitespace:
    """Edge cases involving whitespace-only or heavily whitespaced input."""

    def test_whitespace_only_spaces_returns_one(self):
        body = "    "
        result = get_reading_duration(body)
        assert result == 1

    def test_whitespace_only_tabs_returns_one(self):
        body = "\t\t\t"
        result = get_reading_duration(body)
        assert result == 1

    def test_whitespace_only_newlines_returns_one(self):
        body = "\n\n\n\n"
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_whitespace_only_returns_one(self):
        body = "  \t\n  \t  \n "
        result = get_reading_duration(body)
        assert result == 1

    def test_excessive_whitespace_between_words(self):
        body = "word" + " " * 100 + "word"
        result = get_reading_duration(body)
        assert result == 1

    def test_leading_and_trailing_whitespace_does_not_affect_count(self):
        body = "   " + ("word " * 200).strip() + "   "
        result = get_reading_duration(body)
        assert result == 1

    def test_newlines_between_words_counted_correctly(self):
        body = "\n".join(["word"] * 250)
        result = get_reading_duration(body)
        assert result == 2

    def test_tabs_between_words_counted_correctly(self):
        body = "\t".join(["word"] * 250)
        result = get_reading_duration(body)
        assert result == 2


class TestGetReadingDurationNonLatin:
    """Edge cases involving non-latin characters (e.g., Chinese text)."""

    def test_chinese_text_without_spaces_counts_as_one_word(self):
        # Chinese text with no whitespace is treated as a single "word"
        body = "这是一个测试博客文章的内容"
        result = get_reading_duration(body)
        assert result == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        body = "这 是 一个 测试 博客 文章 的 内容"
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_latin_and_non_latin_text(self):
        body = "Hello 世界 this is 测试 text"
        result = get_reading_duration(body)
        assert result == 1

    def test_large_non_latin_word_count_with_spaces(self):
        body = "词 " * 450
        result = get_reading_duration(body)
        assert result == 3


class TestGetReadingDurationTypeAndReturnValue:
    """Ensures the return type and value constraints are respected."""

    def test_return_type_is_int(self):
        body = "word " * 300
        result = get_reading_duration(body)
        assert isinstance(result, int)

    def test_return_value_never_less_than_one(self):
        for body in ["", " ", "\n", "\t", "word"]:
            result = get_reading_duration(body)
            assert result >= 1

    def test_return_value_is_ceiling_not_floor(self):
        # 201 words / 200 wpm = 1.005 -> should round up to 2, not truncate to 1
        body = "word " * 201
        result = get_reading_duration(body)
        assert result == 2

    def test_large_word_count_scales_correctly(self):
        body = "word " * 2000
        result = get_reading_duration(body)
        assert result == 10

    def test_very_large_word_count(self):
        body = "word " * 1_000_000
        result = get_reading_duration(body)
        assert result == 5000


class TestGetReadingDurationSpecialCharacters:
    """Edge cases with punctuation and special characters."""

    def test_punctuation_heavy_text(self):
        body = "Hello, world! This is a test... Isn't it great? Yes!!"
        result = get_reading_duration(body)
        assert result == 1

    def test_numbers_in_text_counted_as_words(self):
        body = " ".join(str(i) for i in range(250))
        result = get_reading_duration(body)
        assert result == 2

    def test_special_symbols_as_words(self):
        body = "@#$% ^&* () _+ -= [] {} |\\" * 50
        result = get_reading_duration(body)
        assert result >= 1

    def test_repeated_single_character_words(self):
        body = "a " * 500
        result = get_reading_duration(body)
        assert result == 3


class TestGetReadingDurationParametrized:
    """Parametrized tests covering a range of word counts and expected minutes."""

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
            (450, 3),
            (600, 3),
            (601, 4),
            (800, 4),
            (801, 5),
            (1000, 5),
        ],
    )
    def test_various_word_counts(self, word_count, expected_minutes):
        body = "word " * word_count
        result = get_reading_duration(body)
        assert result == expected_minutes

    @pytest.mark.parametrize(
        "body",
        [
            "",
            " ",
            "\t",
            "\n",
            "   \t\n  ",
        ],
    )
    def test_various_empty_or_whitespace_inputs_return_one(self, body):
        result = get_reading_duration(body)
        assert result == 1
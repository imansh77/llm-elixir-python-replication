"""
Comprehensive pytest test suite for get_reading_duration function.

Implementation under test is located in implementation.py
"""
import pytest
from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_empty_string_returns_1(self):
        # AAA: Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_short_text_returns_1(self):
        body = "This is a simple blog post with about fifty words total"
        result = get_reading_duration(body)
        assert result == 1

    def test_exactly_200_words_returns_1(self):
        body = "word " * 200
        result = get_reading_duration(body)
        assert result == 1

    def test_201_words_returns_2(self):
        body = "word " * 201
        result = get_reading_duration(body)
        assert result == 2

    def test_400_words_returns_2(self):
        body = "word " * 400
        result = get_reading_duration(body)
        assert result == 2

    def test_450_words_returns_3(self):
        body = "word " * 450
        result = get_reading_duration(body)
        assert result == 3

    def test_401_words_returns_3(self):
        body = "word " * 401
        result = get_reading_duration(body)
        assert result == 3

    def test_600_words_returns_3(self):
        body = "word " * 600
        result = get_reading_duration(body)
        assert result == 3

    def test_601_words_returns_4(self):
        body = "word " * 601
        result = get_reading_duration(body)
        assert result == 4


class TestGetReadingDurationEdgeCases:
    """Edge cases involving whitespace and empty-like inputs."""

    def test_whitespace_only_string_returns_1(self):
        body = "    "
        result = get_reading_duration(body)
        assert result == 1

    def test_whitespace_with_tabs_and_newlines_returns_1(self):
        body = "\t\n   \n\t"
        result = get_reading_duration(body)
        assert result == 1

    def test_single_word_returns_1(self):
        body = "hello"
        result = get_reading_duration(body)
        assert result == 1

    def test_single_character_returns_1(self):
        body = "a"
        result = get_reading_duration(body)
        assert result == 1

    def test_multiple_spaces_between_words_counted_correctly(self):
        body = "word1     word2     word3"
        result = get_reading_duration(body)
        assert result == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        body = "   word1 word2 word3   "
        result = get_reading_duration(body)
        assert result == 1

    def test_newlines_as_word_separators(self):
        body = "word1\nword2\nword3\nword4"
        result = get_reading_duration(body)
        assert result == 1

    def test_tabs_as_word_separators(self):
        body = "word1\tword2\tword3"
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_whitespace_separators(self):
        body = "word1 \t word2 \n word3 \r\n word4"
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationNonLatin:
    """Tests involving non-latin characters (word counting may be inaccurate)."""

    def test_chinese_text_as_single_word(self):
        # No whitespace between Chinese characters - counted as one "word"
        body = "这是一个测试博客文章的内容"
        result = get_reading_duration(body)
        assert result == 1

    def test_chinese_text_with_spaces(self):
        body = "这是 一个 测试 博客 文章"
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_latin_and_non_latin_text(self):
        body = "This is English mixed with 中文文字 in the same sentence"
        result = get_reading_duration(body)
        assert result == 1

    def test_emoji_as_words(self):
        body = "😀 😃 😄 😁 😆"
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationLargeInputs:
    """Tests with very large word counts."""

    def test_very_large_word_count(self):
        body = "word " * 20000
        result = get_reading_duration(body)
        assert result == 100

    def test_very_large_word_count_with_remainder(self):
        body = "word " * 20001
        result = get_reading_duration(body)
        assert result == 101

    def test_1_million_words(self):
        body = "word " * 1_000_000
        result = get_reading_duration(body)
        assert result == 5000


class TestGetReadingDurationReturnType:
    """Ensure return type is always int."""

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("some normal text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)


class TestGetReadingDurationBoundaryValues:
    """Boundary tests around exact multiples of reading speed (200 wpm)."""

    @pytest.mark.parametrize(
        "word_count,expected",
        [
            (0, 1),
            (1, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (599, 3),
            (600, 3),
            (601, 4),
            (799, 4),
            (800, 4),
            (801, 5),
        ],
    )
    def test_boundary_word_counts(self, word_count, expected):
        body = " ".join(["word"] * word_count)
        result = get_reading_duration(body)
        assert result == expected


class TestGetReadingDurationSpecialCharacters:
    """Tests with punctuation and special characters mixed into words."""

    def test_text_with_punctuation(self):
        body = "Hello, world! This is a test. Isn't it great?"
        result = get_reading_duration(body)
        assert result == 1

    def test_text_with_numbers(self):
        body = "There are 200 words per minute reading speed 123 456 789"
        result = get_reading_duration(body)
        assert result == 1

    def test_text_with_hyphenated_words(self):
        body = "well-known state-of-the-art multi-word-hyphenated-terms"
        result = get_reading_duration(body)
        assert result == 1

    def test_text_with_only_punctuation(self):
        body = "!!! ??? ... ,,, ;;;"
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationDeterminism:
    """Ensure function is deterministic and does not depend on external state."""

    def test_same_input_produces_same_output(self):
        body = "word " * 300
        result1 = get_reading_duration(body)
        result2 = get_reading_duration(body)
        assert result1 == result2

    def test_multiple_calls_are_independent(self):
        short_body = "short text"
        long_body = "word " * 1000

        result_short_1 = get_reading_duration(short_body)
        result_long = get_reading_duration(long_body)
        result_short_2 = get_reading_duration(short_body)

        assert result_short_1 == result_short_2
        assert result_short_1 == 1
        assert result_long == 5
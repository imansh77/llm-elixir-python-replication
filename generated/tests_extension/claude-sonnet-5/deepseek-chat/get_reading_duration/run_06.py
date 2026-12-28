"""
Comprehensive pytest test cases for get_reading_duration function.

The implementation under test is expected to be located in
'implementation.py' in the same directory as this test file.
"""

import pytest
from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_empty_string_returns_one(self):
        # AAA: Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_short_sentence_returns_one(self):
        body = "This is a simple blog post with about fifty words total"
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

    def test_single_word_returns_one(self):
        body = "hello"
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationWhitespace:
    """Tests involving whitespace-heavy or whitespace-only inputs."""

    def test_only_spaces_returns_one(self):
        body = "    "
        result = get_reading_duration(body)
        assert result == 1

    def test_only_tabs_returns_one(self):
        body = "\t\t\t"
        result = get_reading_duration(body)
        assert result == 1

    def test_only_newlines_returns_one(self):
        body = "\n\n\n"
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_whitespace_returns_one(self):
        body = "  \t\n  \t "
        result = get_reading_duration(body)
        assert result == 1

    def test_excessive_whitespace_between_words(self):
        body = "word1     word2\t\tword3\n\nword4"
        result = get_reading_duration(body)
        assert result == 1

    def test_leading_and_trailing_whitespace_does_not_affect_count(self):
        body = "   " + ("word " * 200) + "   "
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationEdgeCases:
    """Edge cases including boundary conditions and unusual inputs."""

    def test_none_like_empty_input(self):
        body = ""
        result = get_reading_duration(body)
        assert result == 1

    def test_single_character(self):
        body = "a"
        result = get_reading_duration(body)
        assert result == 1

    def test_very_large_word_count(self):
        body = "word " * 10000
        result = get_reading_duration(body)
        # 10000 / 200 = 50 exactly
        assert result == 50

    def test_word_count_just_above_multiple_of_200(self):
        body = "word " * 601
        # 601 / 200 = 3.005 -> ceil = 4
        result = get_reading_duration(body)
        assert result == 4

    def test_word_count_just_below_multiple_of_200(self):
        body = "word " * 599
        # 599 / 200 = 2.995 -> ceil = 3
        result = get_reading_duration(body)
        assert result == 3

    def test_non_latin_characters_chinese_text(self):
        # Chinese text without spaces is treated as a single "word" due to
        # whitespace-based splitting.
        body = "这是一个测试博客文章的内容"
        result = get_reading_duration(body)
        assert result == 1

    def test_non_latin_characters_with_spaces(self):
        body = "这 是 一 个 测 试"
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_latin_and_non_latin_text(self):
        body = "Hello 世界 this is a test 测试"
        result = get_reading_duration(body)
        assert result == 1

    def test_punctuation_heavy_text(self):
        body = "!!! ??? ... ,,, ;;; :::"
        result = get_reading_duration(body)
        assert result == 1

    def test_numbers_as_words(self):
        body = "1 2 3 4 5 6 7 8 9 10"
        result = get_reading_duration(body)
        assert result == 1

    def test_single_long_string_no_spaces(self):
        body = "a" * 10000
        # No whitespace means this counts as a single word
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationReturnType:
    """Tests verifying the return type is always an integer."""

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("word " * 250)
        assert isinstance(result, int)

    def test_return_type_is_int_for_whitespace_only(self):
        result = get_reading_duration("   ")
        assert isinstance(result, int)

    def test_return_value_never_less_than_one(self):
        test_cases = ["", " ", "\n", "\t", "word", "word " * 199]
        for body in test_cases:
            result = get_reading_duration(body)
            assert result >= 1


class TestGetReadingDurationParametrized:
    """Parametrized tests covering a range of word counts and expectations."""

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (0, 1),
            (1, 1),
            (100, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (250, 2),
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
            "   ",
            "\t",
            "\n",
            "\r\n",
            "     \t\t\n\n   ",
        ],
    )
    def test_empty_or_whitespace_inputs_always_return_one(self, body):
        result = get_reading_duration(body)
        assert result == 1


class TestGetReadingDurationRealisticContent:
    """Tests simulating realistic blog post content."""

    def test_realistic_short_post(self):
        body = (
            "Today I want to talk about the importance of testing software. "
            "Testing helps catch bugs early and improves overall code quality."
        )
        result = get_reading_duration(body)
        assert result == 1

    def test_realistic_medium_post(self):
        paragraph = (
            "In this comprehensive guide, we will explore various aspects "
            "of software development including best practices, common "
            "pitfalls, and how to write maintainable code that scales well "
            "over time as your application grows in complexity and size. "
        )
        # Repeat paragraph to simulate a longer post (~40 words each, x15 = ~600 words)
        body = paragraph * 15
        result = get_reading_duration(body)
        assert result >= 2

    def test_realistic_long_post(self):
        paragraph = "word " * 50
        body = paragraph * 20  # 1000 words
        result = get_reading_duration(body)
        assert result == 5
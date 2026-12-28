"""
Comprehensive pytest test suite for get_reading_duration.

The implementation under test is expected to be located in
'implementation.py' in the same directory as this test file.
"""

import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_normal_short_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_long_post_returns_expected_minutes(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_exactly_200_words_returns_one(self):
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


class TestGetReadingDurationWhitespace:
    """Tests involving whitespace-only or whitespace-heavy input."""

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\n\t   \n") == 1

    def test_excessive_whitespace_between_words(self):
        text = "word" + " " * 50 + "word" + " " * 50 + "word"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   " + ("word " * 200).strip() + "   "
        assert get_reading_duration(text) == 1

    def test_newlines_as_word_separators(self):
        text = "\n".join(["word"] * 200)
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_separators(self):
        text = "word\tword\nword word\r\nword"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationEdgeCases:
    """Edge cases and boundary conditions."""

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_single_character_returns_one(self):
        assert get_reading_duration("a") == 1

    def test_none_like_falsy_but_valid_string(self):
        # Explicit empty string edge case (falsy string)
        assert get_reading_duration("") == 1

    def test_very_large_input(self):
        text = "word " * 1_000_000
        expected = (1_000_000 + 199) // 200
        assert get_reading_duration(text) == expected

    def test_exact_multiple_boundary(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_one_word_over_multiple_boundary(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_minimum_always_at_least_one(self):
        for text in ["", " ", "\n", "\t", "a", "word " * 1]:
            assert get_reading_duration(text) >= 1


class TestGetReadingDurationNonLatinAndSpecialCharacters:
    """Tests involving non-latin characters and special punctuation."""

    def test_chinese_characters_no_spaces_counts_as_one_word(self):
        # Chinese text without spaces is treated as a single "word"
        text = "这是一个测试博客文章的内容示例文本"
        assert get_reading_duration(text) == 1

    def test_chinese_characters_with_spaces(self):
        text = "这 是 一个 测试 博客 文章"
        assert get_reading_duration(text) == 1

    def test_mixed_latin_and_non_latin_text(self):
        text = "Hello world 你好 世界 test text"
        assert get_reading_duration(text) == 1

    def test_punctuation_heavy_text(self):
        text = "Hello, world! This... is a test; with punctuation: everywhere?"
        assert get_reading_duration(text) == 1

    def test_numbers_and_symbols_as_words(self):
        text = " ".join(["123", "@#$", "456.78", "word"] * 60)
        word_count = len(text.split())
        expected = max(1, (word_count + 199) // 200)
        assert get_reading_duration(text) == expected

    def test_emoji_as_words(self):
        text = "😀 😃 😄 😁 " * 60
        assert get_reading_duration(text) == 1


class TestGetReadingDurationReturnType:
    """Ensure the return type and value semantics are correct."""

    def test_return_type_is_int(self):
        result = get_reading_duration("word " * 300)
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_result_is_always_positive(self):
        for word_count in [0, 1, 100, 200, 201, 999, 1000]:
            text = "word " * word_count
            result = get_reading_duration(text)
            assert result > 0


class TestGetReadingDurationParametrized:
    """Parametrized tests covering a range of word counts."""

    @pytest.mark.parametrize(
        "word_count, expected_minutes",
        [
            (0, 1),
            (1, 1),
            (50, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (350, 2),
            (400, 2),
            (401, 3),
            (600, 3),
            (601, 4),
            (800, 4),
            (1000, 5),
        ],
    )
    def test_various_word_counts(self, word_count, expected_minutes):
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes

    @pytest.mark.parametrize(
        "text",
        [
            "",
            " ",
            "   ",
            "\t",
            "\n",
            "\r\n",
            "\t\n  \t",
        ],
    )
    def test_various_whitespace_inputs_return_one(self, text):
        assert get_reading_duration(text) == 1
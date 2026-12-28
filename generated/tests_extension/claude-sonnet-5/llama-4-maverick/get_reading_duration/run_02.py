import math
import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_whitespace_with_tabs_and_newlines_returns_one(self):
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_short_normal_paragraph(self):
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

    def test_401_words_returns_three(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_450_words_returns_three(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_600_words_returns_three(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_four(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_1000_words_returns_five(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    def test_single_character_string(self):
        assert get_reading_duration("a") == 1

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_newlines_as_separators(self):
        text = "word1\nword2\nword3\nword4"
        assert get_reading_duration(text) == 1

    def test_tabs_as_separators(self):
        text = "word1\tword2\tword3"
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_separators(self):
        text = "word1 \t word2 \n word3"
        assert get_reading_duration(text) == 1

    def test_non_latin_chinese_characters(self):
        # Chinese text without spaces is counted as a single "word"
        text = "这是一个测试博客文章"
        assert get_reading_duration(text) == 1

    def test_non_latin_chinese_with_spaces(self):
        text = "这是 一个 测试 博客 文章"
        assert get_reading_duration(text) == 1

    def test_return_type_is_int(self):
        result = get_reading_duration("some words here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    def test_minimum_value_is_always_one(self):
        assert get_reading_duration("") >= 1
        assert get_reading_duration(" ") >= 1
        assert get_reading_duration("one") >= 1

    def test_large_word_count(self):
        text = "word " * 100000
        expected = math.ceil(100000 / 200)
        assert get_reading_duration(text) == expected

    def test_word_count_boundary_just_under_multiple(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_word_count_boundary_just_over_multiple(self):
        text = "word " * 200 + "extra"
        assert get_reading_duration(text) == 2

    def test_punctuation_counted_as_part_of_words(self):
        text = "Hello, world! This is a test."
        # 6 whitespace-separated tokens
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "123 456 789 " * 100
        word_count = len(text.split())
        expected = max(1, math.ceil(word_count / 200))
        assert get_reading_duration(text) == expected

    def test_special_characters_only(self):
        text = "!@# $%^ &*("
        assert get_reading_duration(text) == 1

    def test_unicode_emoji_words(self):
        text = "😀 😃 😄 😁 😆"
        assert get_reading_duration(text) == 1

    def test_consistency_with_manual_calculation(self):
        word_count = 350
        text = "word " * word_count
        expected = max(1, math.ceil(word_count / 200))
        assert get_reading_duration(text) == expected

    @pytest.mark.parametrize("word_count,expected", [
        (0, 1),
        (1, 1),
        (100, 1),
        (200, 1),
        (201, 2),
        (399, 2),
        (400, 2),
        (401, 3),
        (600, 3),
        (601, 4),
        (800, 4),
        (801, 5),
        (1000, 5),
    ])
    def test_parametrized_word_counts(self, word_count, expected):
        text = "word " * word_count
        assert get_reading_duration(text) == expected

    def test_single_very_long_word(self):
        text = "a" * 10000
        assert get_reading_duration(text) == 1

    def test_body_with_only_newlines(self):
        text = "\n\n\n\n\n"
        assert get_reading_duration(text) == 1

    def test_body_with_carriage_returns(self):
        text = "word1\r\nword2\r\nword3"
        assert get_reading_duration(text) == 1

    def test_negative_like_scenario_not_possible_but_zero_words(self):
        # No words at all should still give minimum of 1
        assert get_reading_duration("") == 1

    def test_realistic_blog_post_content(self):
        text = " ".join(["lorem"] * 250)
        assert get_reading_duration(text) == 2
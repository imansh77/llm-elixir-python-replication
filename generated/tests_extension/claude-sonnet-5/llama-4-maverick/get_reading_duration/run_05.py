import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Tests for basic/happy path behavior."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_short_paragraph_returns_one(self):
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


class TestGetReadingDurationEdgeCases:
    """Tests for edge cases and unusual inputs."""

    def test_none_like_zero_words_returns_one(self):
        assert get_reading_duration("") == 1

    def test_multiple_spaces_between_words(self):
        text = "word1     word2       word3"
        assert get_reading_duration(text) == 1

    def test_tabs_and_newlines_as_whitespace(self):
        text = "word1\tword2\nword3\r\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_only_newlines(self):
        text = "\n\n\n\n"
        assert get_reading_duration(text) == 1

    def test_only_tabs(self):
        text = "\t\t\t"
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_only(self):
        text = " \t\n \r\n "
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_chinese_no_spaces(self):
        # Chinese text without spaces is treated as a single "word"
        text = "这是一个测试博客文章内容"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        text = "这是 一个 测试 博客 文章 内容"
        assert get_reading_duration(text) == 1

    def test_single_character_words(self):
        text = "a " * 200
        assert get_reading_duration(text) == 1

    def test_punctuation_counted_as_part_of_words(self):
        text = "Hello, world! This is a test... Isn't it great?"
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "123 456 789 " * 100  # 300 "words"
        assert get_reading_duration(text) == 2

    def test_very_long_single_word(self):
        text = "a" * 10000
        assert get_reading_duration(text) == 1

    def test_special_characters_only(self):
        text = "!!! ??? ... --- ***"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationScaling:
    """Tests to verify correct rounding/ceiling behavior at boundaries."""

    @pytest.mark.parametrize("word_count,expected", [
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
        (1000, 5),
        (1001, 6),
    ])
    def test_word_count_boundaries(self, word_count, expected):
        text = "word " * word_count
        assert get_reading_duration(text) == expected

    def test_large_input_returns_expected_minutes(self):
        word_count = 10000
        text = "word " * word_count
        expected = math.ceil(word_count / 200)
        assert get_reading_duration(text) == expected


class TestGetReadingDurationReturnType:
    """Tests to verify return type correctness."""

    def test_return_type_is_int(self):
        result = get_reading_duration("some sample text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_input(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    def test_minimum_value_is_one(self):
        # No matter how few words, minimum should always be 1
        for text in ["", " ", "a", "hello world"]:
            assert get_reading_duration(text) >= 1
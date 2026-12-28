import pytest
from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests for get_reading_duration."""

    def test_normal_short_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total"
        assert get_reading_duration(text) == 1

    def test_long_post_returns_three(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_exact_200_words_returns_one(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_exact_400_words_returns_two(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_201_words_returns_two(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_199_words_returns_one(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1


class TestGetReadingDurationEdgeCases:
    """Edge cases explicitly mentioned in the specification."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\n\t   \n") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_non_latin_characters_chinese_text(self):
        # Chinese text without spaces is treated as a single "word"
        text = "这是一个测试博客文章内容"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        text = "这是 一个 测试 博客 文章 内容"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationRounding:
    """Tests that verify ceiling (round-up) behavior."""

    def test_one_word_over_boundary_rounds_up(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_600_words_returns_three(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_four(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_800_words_returns_four(self):
        text = "word " * 800
        assert get_reading_duration(text) == 4


class TestGetReadingDurationWhitespaceHandling:
    """Tests for various whitespace configurations."""

    def test_multiple_spaces_between_words(self):
        text = "word1    word2     word3"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_newlines_between_words(self):
        text = "word1\nword2\nword3"
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_characters(self):
        text = "word1\tword2\nword3 word4"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationReturnType:
    """Ensure return type is always int."""

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("some normal text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)


class TestGetReadingDurationMinimumValue:
    """Ensure the function never returns less than 1."""

    @pytest.mark.parametrize("text", [
        "",
        " ",
        "   ",
        "\t",
        "\n",
        "a",
        "one two",
    ])
    def test_minimum_value_is_one(self, text):
        assert get_reading_duration(text) >= 1

    def test_never_returns_zero_or_negative(self):
        for word_count in [0, 1, 5, 50, 199, 200, 201]:
            text = "word " * word_count
            assert get_reading_duration(text) >= 1


class TestGetReadingDurationLargeInputs:
    """Tests with very large word counts."""

    def test_very_large_word_count(self):
        text = "word " * 100000
        assert get_reading_duration(text) == 500

    def test_extremely_large_word_count(self):
        text = "word " * 1000000
        assert get_reading_duration(text) == 5000
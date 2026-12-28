import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    # --- Basic / happy path tests ---

    def test_empty_string_returns_1(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_1(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_1(self):
        assert get_reading_duration("word") == 1

    def test_short_paragraph_returns_1(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_exactly_200_words_returns_1(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_2(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_2(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_401_words_returns_3(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_450_words_returns_3(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_600_words_returns_3(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_4(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    # --- Edge cases with whitespace ---

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_tabs_and_newlines(self):
        text = "word1\tword2\nword3\r\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_newline_only_string(self):
        assert get_reading_duration("\n\n\n") == 1

    def test_tab_only_string(self):
        assert get_reading_duration("\t\t\t") == 1

    def test_mixed_whitespace_only(self):
        assert get_reading_duration(" \t\n \t\n ") == 1

    # --- Non-latin / unicode characters ---

    def test_chinese_text_treated_as_single_word_if_no_spaces(self):
        text = "这是一个测试博客文章内容"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces(self):
        text = "这是 一个 测试 博客 文章 内容"
        assert get_reading_duration(text) == 1

    def test_mixed_latin_and_non_latin(self):
        text = "Hello 世界 this is a test 测试"
        assert get_reading_duration(text) == 1

    def test_emoji_words(self):
        text = "😀 😃 😄 😁 😆" * 50
        assert get_reading_duration(text) >= 1

    # --- Large inputs ---

    def test_very_large_input(self):
        text = "word " * 20000
        expected = 100
        assert get_reading_duration(text) == expected

    def test_large_input_rounding_up(self):
        text = "word " * 20001
        assert get_reading_duration(text) == 101

    # --- Return type checks ---

    def test_return_type_is_int(self):
        result = get_reading_duration("some text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    # --- Minimum value guarantee ---

    def test_never_returns_less_than_1(self):
        test_cases = ["", " ", "\t", "\n", "word", "a b c"]
        for case in test_cases:
            assert get_reading_duration(case) >= 1

    # --- Punctuation and special characters ---

    def test_punctuation_counted_as_part_of_words(self):
        text = "Hello, world! This is a test."
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "123 456 789 " * 100
        assert get_reading_duration(text) == 2

    def test_special_characters_only(self):
        text = "!@# $%^ &*() " * 100
        assert get_reading_duration(text) == 2

    # --- Parametrized comprehensive tests ---

    @pytest.mark.parametrize("word_count,expected", [
        (0, 1),
        (1, 1),
        (100, 1),
        (200, 1),
        (201, 2),
        (399, 2),
        (400, 2),
        (401, 3),
        (599, 3),
        (600, 3),
        (601, 4),
        (1000, 5),
        (2000, 10),
    ])
    def test_word_count_to_minutes_mapping(self, word_count, expected):
        text = "word " * word_count
        assert get_reading_duration(text) == expected

    @pytest.mark.parametrize("body", [
        "",
        " ",
        "  ",
        "\t",
        "\n",
        "\r\n",
        "   \t\n  ",
    ])
    def test_empty_or_whitespace_inputs_return_1(self, body):
        assert get_reading_duration(body) == 1
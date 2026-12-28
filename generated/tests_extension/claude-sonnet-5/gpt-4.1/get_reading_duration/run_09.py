import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    # --- Basic / happy path cases ---

    def test_normal_short_paragraph_returns_one_minute(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_exactly_200_words_returns_one_minute(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_two_minutes(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_two_minutes(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_450_words_returns_three_minutes(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_1000_words_returns_five_minutes(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    def test_single_word_returns_one_minute(self):
        assert get_reading_duration("hello") == 1

    # --- Edge cases ---

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\t\n   \n") == 1

    def test_single_space_returns_one(self):
        assert get_reading_duration(" ") == 1

    def test_none_like_minimal_content_returns_one(self):
        assert get_reading_duration("a") == 1

    # --- Whitespace handling ---

    def test_words_with_extra_whitespace_between(self):
        text = "word    " * 200  # extra spaces shouldn't add extra words
        assert get_reading_duration(text) == 1

    def test_words_with_newlines_and_tabs_as_separators(self):
        text = "\n\t".join(["word"] * 400)
        assert get_reading_duration(text) == 2

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   " + ("word " * 200) + "   "
        assert get_reading_duration(text) == 1

    # --- Non-latin / unicode characters ---

    def test_non_latin_characters_chinese_text(self):
        # Chinese text without spaces is treated as a single "word"
        text = "这是一个测试博客文章内容"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        text = "这是 一个 测试 博客 文章 内容 " * 40  # 240 whitespace-separated tokens
        assert get_reading_duration(text) == 2

    def test_mixed_latin_and_non_latin_text(self):
        text = "hello 世界 " * 150  # 300 tokens
        assert get_reading_duration(text) == 2

    # --- Boundary / rounding behavior ---

    def test_199_words_returns_one_minute(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_boundary_just_over_multiple_of_200(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_boundary_exact_multiple_of_200_no_extra(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    # --- Return type validation ---

    def test_return_type_is_int(self):
        result = get_reading_duration("some words here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    # --- Consistency with math.ceil logic ---

    @pytest.mark.parametrize("word_count", [1, 50, 199, 200, 201, 350, 400, 401, 999, 1000, 1001])
    def test_matches_expected_ceil_formula(self, word_count):
        text = "word " * word_count
        expected = max(math.ceil(word_count / 200), 1)
        assert get_reading_duration(text) == expected

    # --- Large input stress test ---

    def test_very_large_input(self):
        text = "word " * 1_000_000
        expected = math.ceil(1_000_000 / 200)
        assert get_reading_duration(text) == expected

    # --- Punctuation and special characters ---

    def test_text_with_punctuation(self):
        text = "Hello, world! This is a test. " * 30  # multiple sentences
        word_count = len(text.split())
        expected = max(math.ceil(word_count / 200), 1)
        assert get_reading_duration(text) == expected

    def test_text_with_only_punctuation_symbols(self):
        text = "!!! ??? ... ---"
        assert get_reading_duration(text) == 1
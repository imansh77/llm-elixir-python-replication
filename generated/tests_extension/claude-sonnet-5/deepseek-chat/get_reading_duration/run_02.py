import math
import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # --- Basic happy path tests ---

    def test_normal_short_paragraph_returns_one_minute(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_long_post_returns_expected_minutes(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_exactly_200_words_returns_1_minute(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_exactly_201_words_returns_2_minutes(self):
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_exactly_400_words_returns_2_minutes(self):
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_exactly_401_words_returns_3_minutes(self):
        text = "word " * 401
        assert get_reading_duration(text) == 3

    # --- Edge cases ---

    def test_empty_string_returns_1(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_1(self):
        assert get_reading_duration("    ") == 1

    def test_whitespace_only_string_with_tabs_newlines_returns_1(self):
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_single_word_returns_1(self):
        assert get_reading_duration("hello") == 1

    def test_few_words_returns_1(self):
        assert get_reading_duration("a few words here") == 1

    def test_none_like_low_word_count_returns_minimum_1(self):
        assert get_reading_duration("one") == 1

    # --- Non-latin / unicode text ---

    def test_chinese_text_counted_as_single_token_returns_1(self):
        # No whitespace between chinese characters, counted as a single word
        text = "这是一个测试博客文章内容"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces_counts_tokens(self):
        text = "这是 一个 测试 博客 文章 内容 " * 40  # 240 tokens
        assert get_reading_duration(text) == 2

    def test_mixed_language_text(self):
        text = "Hello 世界 this is a mixed language test"
        assert get_reading_duration(text) == 1

    # --- Formatting / whitespace variations ---

    def test_multiple_spaces_between_words_does_not_affect_count(self):
        text = "word " * 200
        text_extra_spaces = "word    " * 200
        assert get_reading_duration(text) == get_reading_duration(text_extra_spaces)

    def test_newlines_and_tabs_as_separators(self):
        text = "word\n" * 200
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   " + ("word " * 200) + "   "
        assert get_reading_duration(text) == 1

    # --- Large input ---

    def test_very_large_input(self):
        text = "word " * 100000
        expected = math.ceil(100000 / 200)
        assert get_reading_duration(text) == expected

    # --- Return type check ---

    def test_return_type_is_int(self):
        result = get_reading_duration("word " * 300)
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    # --- Parametrized comprehensive coverage ---

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (0, 1),
            (1, 1),
            (100, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (600, 3),
            (601, 4),
            (1000, 5),
        ],
    )
    def test_word_count_to_minutes_mapping(self, word_count, expected_minutes):
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes

    def test_punctuation_only_string(self):
        text = "!!! ??? ... ,,,"
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "123 456 789 " * 100  # 300 tokens
        assert get_reading_duration(text) == 2
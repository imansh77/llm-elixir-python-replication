import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    # --- Basic / happy path cases ---

    def test_normal_short_paragraph(self):
        text = "This is a simple blog post with about fifty words total"
        assert get_reading_duration(text) == 1

    def test_example_long_post_450_words(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_exact_200_words_returns_1(self):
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

    def test_1000_words_returns_5(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    # --- Edge cases ---

    def test_empty_string_returns_1(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_1(self):
        assert get_reading_duration("    ") == 1

    def test_whitespace_with_tabs_and_newlines_returns_1(self):
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_single_word_returns_1(self):
        assert get_reading_duration("hello") == 1

    def test_single_character_returns_1(self):
        assert get_reading_duration("a") == 1

    # --- Whitespace handling ---

    def test_multiple_spaces_between_words(self):
        text = "word " * 200  # base case
        text_extra_spaces = "word    " * 200  # more spaces, same word count
        assert get_reading_duration(text) == get_reading_duration(text_extra_spaces)

    def test_newlines_and_tabs_as_separators(self):
        text = "word\nword\tword\nword " * 50  # 200 words total
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   " + ("word " * 200) + "   "
        assert get_reading_duration(text) == 1

    # --- Non-latin characters ---

    def test_chinese_text_no_spaces_counts_as_one_word(self):
        text = "这是一个测试博客文章的内容"
        # No whitespace, so entire string is treated as a single word.
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces(self):
        text = "这是 一个 测试 博客 文章"
        # 5 whitespace-separated tokens
        assert get_reading_duration(text) == 1

    def test_mixed_language_text(self):
        text = "hello 世界 " * 150  # 300 tokens
        assert get_reading_duration(text) == 2

    # --- Return type validation ---

    def test_return_type_is_int(self):
        result = get_reading_duration("hello world")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    # --- Minimum value guarantee ---

    def test_minimum_value_is_always_at_least_1(self):
        assert get_reading_duration("") >= 1
        assert get_reading_duration(" ") >= 1
        assert get_reading_duration("one word") >= 1

    # --- Rounding behavior (ceiling) ---

    def test_rounding_up_for_partial_minute(self):
        # 1 word over a full minute's worth should round up
        text = "word " * 201
        assert get_reading_duration(text) == math.ceil(201 / 200)

    def test_rounding_exact_boundary(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_rounding_one_over_boundary(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    # --- Large input scale ---

    def test_very_large_input(self):
        text = "word " * 1_000_000
        expected = math.ceil(1_000_000 / 200)
        assert get_reading_duration(text) == expected

    # --- Special characters / punctuation ---

    def test_punctuation_counted_as_part_of_words(self):
        text = "Hello, world! This is a test."
        # 6 whitespace-separated tokens
        assert get_reading_duration(text) == 1

    def test_numbers_and_symbols_as_words(self):
        text = "123 456 789 $$$ ### @@@"
        assert get_reading_duration(text) == 1

    # --- Parametrized comprehensive checks ---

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
            (599, 3),
            (600, 3),
            (601, 4),
            (2000, 10),
        ],
    )
    def test_parametrized_word_counts(self, word_count, expected_minutes):
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes
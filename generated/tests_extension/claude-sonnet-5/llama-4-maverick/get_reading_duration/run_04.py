import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    # -------------------
    # Basic / happy path
    # -------------------

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_short_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total"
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

    def test_450_words_returns_three(self):
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_600_words_returns_three(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3

    def test_601_words_returns_four(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    # -------------------
    # Whitespace handling
    # -------------------

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_tabs_and_newlines_as_separators(self):
        text = "word1\tword2\nword3\r\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_newline_separated_large_text(self):
        text = "\n".join(["word"] * 500)
        assert get_reading_duration(text) == 3

    # -------------------
    # Non-latin / unicode
    # -------------------

    def test_non_latin_characters_single_token(self):
        # Chinese text with no spaces counts as a single "word" via whitespace split
        text = "这是一个测试博客文章的内容"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        text = "这 是 一 个 测 试 " * 40  # 240 whitespace-separated tokens
        assert get_reading_duration(text) == 2

    def test_mixed_latin_and_non_latin(self):
        text = "hello 世界 " * 150  # 300 tokens
        assert get_reading_duration(text) == 2

    def test_emoji_characters(self):
        text = "😀 😃 😄 😁 " * 60  # 240 tokens
        assert get_reading_duration(text) == 2

    # -------------------
    # Edge cases
    # -------------------

    def test_none_like_zero_words_string_of_symbols_no_spaces(self):
        text = "!!!"
        assert get_reading_duration(text) == 1

    def test_very_large_input(self):
        text = "word " * 20000  # 20000 words -> 100 minutes
        assert get_reading_duration(text) == 100

    def test_word_count_just_above_multiple_of_200(self):
        text = "word " * 1001  # 1001 / 200 = 5.005 -> ceil 6
        assert get_reading_duration(text) == 6

    def test_return_type_is_int(self):
        result = get_reading_duration("hello world")
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_input(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    def test_single_character_string(self):
        assert get_reading_duration("a") == 1

    def test_only_punctuation_multiple_tokens(self):
        text = "! ? . , ; :"
        assert get_reading_duration(text) == 1

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
            (1, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (1000, 5),
            (1001, 6),
        ],
    )
    def test_parametrized_word_counts(self, word_count, expected_minutes):
        text = "word " * word_count
        assert get_reading_duration(text) == expected_minutes

    def test_matches_manual_ceiling_calculation(self):
        text = "word " * 733
        expected = max(math.ceil(733 / 200), 1)
        assert get_reading_duration(text) == expected
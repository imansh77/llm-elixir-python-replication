import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # ---- Basic / happy path cases ----

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("Hello") == 1

    def test_short_sentence_returns_one(self):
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

    # ---- Whitespace handling ----

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_tabs_and_newlines_as_separators(self):
        text = "word1\tword2\nword3\r\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        text = "   " + ("word " * 200) + "   "
        assert get_reading_duration(text) == 1

    def test_only_newlines_returns_one(self):
        assert get_reading_duration("\n\n\n\n") == 1

    def test_only_tabs_returns_one(self):
        assert get_reading_duration("\t\t\t") == 1

    def test_mixed_whitespace_characters(self):
        text = "\n\t  \r\n  "
        assert get_reading_duration(text) == 1

    # ---- Non-latin / unicode characters ----

    def test_chinese_text_counted_as_single_word(self):
        # No whitespace between Chinese characters -> counted as one "word"
        text = "这是一个测试博客文章的内容"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces(self):
        text = "这 是 一个 测试 博客 文章"
        # 6 whitespace-separated tokens
        assert get_reading_duration(text) == 1

    def test_mixed_language_text(self):
        text = "Hello world 你好世界 " * 100
        # each repetition contributes 3 tokens => 300 words
        assert get_reading_duration(text) == 2

    def test_emoji_and_symbols_counted_as_words(self):
        text = "🙂 🎉 🚀 " * 100  # 300 tokens
        assert get_reading_duration(text) == 2

    # ---- Punctuation and special characters ----

    def test_punctuation_attached_to_words(self):
        text = "Hello, world! This is a test."
        # 6 tokens
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "123 456 789 " * 100  # 300 tokens
        assert get_reading_duration(text) == 2

    def test_hyphenated_words_count_as_one_token(self):
        text = "well-known state-of-the-art " * 100  # 200 tokens
        assert get_reading_duration(text) == 1

    # ---- Return type checks ----

    def test_return_type_is_int(self):
        result = get_reading_duration("word " * 300)
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    # ---- Large input performance / correctness ----

    def test_very_large_input(self):
        text = "word " * 1_000_000
        expected = math.ceil(1_000_000 / 200)
        assert get_reading_duration(text) == expected

    def test_minimum_value_is_always_one(self):
        for text in ["", " ", "\n", "\t", "word"]:
            assert get_reading_duration(text) >= 1

    # ---- Parametrized boundary tests ----

    @pytest.mark.parametrize(
        "word_count,expected",
        [
            (1, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (799, 4),
            (800, 4),
            (801, 5),
        ],
    )
    def test_boundary_word_counts(self, word_count, expected):
        text = "word " * word_count
        assert get_reading_duration(text) == expected

    @pytest.mark.parametrize("body", ["", " ", "   \n\t  "])
    def test_various_empty_like_inputs_return_one(self, body):
        assert get_reading_duration(body) == 1
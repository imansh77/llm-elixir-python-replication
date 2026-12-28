import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # ---------- Basic / happy path cases ----------

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_short_sentence_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_exactly_200_words_returns_one(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_returns_two(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_returns_two(self):
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_450_words_returns_three(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_600_words_returns_three(self):
        body = "word " * 600
        assert get_reading_duration(body) == 3

    def test_601_words_returns_four(self):
        body = "word " * 601
        assert get_reading_duration(body) == 4

    # ---------- Whitespace edge cases ----------

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\t\n") == 1

    def test_mixed_whitespace_returns_one(self):
        assert get_reading_duration("   \t  \n  ") == 1

    def test_words_with_excessive_whitespace_between(self):
        body = "word1     word2\t\tword3\nword4"
        assert get_reading_duration(body) == 1

    def test_leading_trailing_whitespace_does_not_affect_count(self):
        body = "   " + "word " * 200 + "   "
        assert get_reading_duration(body) == 1

    # ---------- Non-latin / special characters ----------

    def test_chinese_text_counted_as_single_word_block(self):
        # No whitespace between Chinese characters, so entire string is one "word"
        text = "这是一个测试博客文章内容"
        assert get_reading_duration(text) == 1

    def test_chinese_text_with_spaces(self):
        text = "这 是 一 个 测 试" * 40  # repeated block, still whitespace separated tokens
        result = get_reading_duration(text)
        assert isinstance(result, int)
        assert result >= 1

    def test_mixed_language_text(self):
        text = "Hello 世界 this is a test 测试文本"
        assert get_reading_duration(text) == 1

    def test_emojis_and_symbols(self):
        text = "🚀 🔥 💻 " * 250
        result = get_reading_duration(text)
        assert result == math.ceil(250 / 200)

    # ---------- Numeric / punctuation heavy content ----------

    def test_numbers_as_words(self):
        text = " ".join(str(i) for i in range(300))
        assert get_reading_duration(text) == 2

    def test_punctuation_heavy_text(self):
        text = "Hello, world! This... is a test; with: punctuation? Yes/No."
        result = get_reading_duration(text)
        assert result == 1

    # ---------- Return type checks ----------

    def test_return_type_is_int(self):
        assert isinstance(get_reading_duration("word " * 200), int)

    def test_return_type_is_int_for_empty(self):
        assert isinstance(get_reading_duration(""), int)

    # ---------- Minimum value guarantee ----------

    @pytest.mark.parametrize("body", [
        "",
        "   ",
        "\n\n\n",
        "single",
        "two words",
    ])
    def test_minimum_return_value_is_one(self, body):
        assert get_reading_duration(body) >= 1

    # ---------- Large input stress test ----------

    def test_very_large_word_count(self):
        body = "word " * 1_000_000
        expected = math.ceil(1_000_000 / 200)
        assert get_reading_duration(body) == expected

    # ---------- Boundary values around division ----------

    @pytest.mark.parametrize("word_count,expected", [
        (1, 1),
        (199, 1),
        (200, 1),
        (399, 2),
        (400, 2),
        (401, 3),
    ])
    def test_boundary_word_counts(self, word_count, expected):
        body = "word " * word_count
        assert get_reading_duration(body) == expected

    # ---------- Single word input ----------

    def test_single_word(self):
        assert get_reading_duration("hello") == 1

    def test_single_character(self):
        assert get_reading_duration("a") == 1
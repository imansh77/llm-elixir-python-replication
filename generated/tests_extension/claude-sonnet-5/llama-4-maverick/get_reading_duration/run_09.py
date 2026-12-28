import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # ---------- Basic / Happy path ----------

    def test_normal_paragraph_returns_one_minute(self):
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_exactly_200_words_returns_one_minute(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_returns_two_minutes(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_returns_two_minutes(self):
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_450_words_returns_three_minutes(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_1000_words_returns_five_minutes(self):
        body = "word " * 1000
        assert get_reading_duration(body) == 5

    # ---------- Edge cases ----------

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_whitespace_with_tabs_and_newlines_returns_one(self):
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_few_words_returns_one(self):
        assert get_reading_duration("just a few words here") == 1

    def test_199_words_returns_one(self):
        body = "word " * 199
        assert get_reading_duration(body) == 1

    def test_201_words_rounds_up_correctly(self):
        body = "word " * 201
        # 201/200 = 1.005 -> ceil = 2
        assert get_reading_duration(body) == 2

    # ---------- Whitespace handling ----------

    def test_multiple_spaces_between_words(self):
        body = "word1    word2     word3"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace(self):
        body = "   " + "word " * 200 + "   "
        assert get_reading_duration(body) == 1

    def test_newlines_and_tabs_as_separators(self):
        body = "word1\nword2\tword3\n\tword4"
        assert get_reading_duration(body) == 1

    def test_mixed_whitespace_word_count(self):
        body = "\n".join(["word"] * 201)
        assert get_reading_duration(body) == 2

    # ---------- Non-latin / unicode characters ----------

    def test_chinese_text_counted_as_whitespace_tokens(self):
        # Chinese text without spaces is treated as a single "word"
        body = "这是一个测试博客文章的内容"
        assert get_reading_duration(body) == 1

    def test_chinese_text_with_spaces(self):
        body = "这是 一个 测试 博客 文章 的 内容"
        assert get_reading_duration(body) == 1

    def test_mixed_language_text(self):
        body = "Hello 世界 this is a test 你好"
        assert get_reading_duration(body) == 1

    def test_emoji_and_symbols_as_words(self):
        body = "😀 😃 😄 😁 " * 60  # 240 tokens
        assert get_reading_duration(body) == 2

    # ---------- Large inputs ----------

    def test_very_large_input(self):
        body = "word " * 200000
        expected = math.ceil(200000 / 200)
        assert get_reading_duration(body) == expected

    def test_large_input_with_single_long_token(self):
        # One extremely long "word" without spaces still counts as 1 word
        body = "a" * 100000
        assert get_reading_duration(body) == 1

    # ---------- Return type check ----------

    def test_return_type_is_int(self):
        result = get_reading_duration("some words in a sentence")
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_input(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    # ---------- Punctuation and special characters ----------

    def test_punctuation_does_not_affect_word_count(self):
        body = "Hello, world! This is a test."
        assert get_reading_duration(body) == 1

    def test_numbers_as_words(self):
        body = "123 456 789 " * 100  # 300 tokens
        assert get_reading_duration(body) == 2

    # ---------- Parametrized comprehensive checks ----------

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
            (600, 3),
            (601, 4),
            (800, 4),
            (801, 5),
        ],
    )
    def test_word_count_to_minutes_mapping(self, word_count, expected_minutes):
        body = "word " * word_count
        assert get_reading_duration(body) == expected_minutes
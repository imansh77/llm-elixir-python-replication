import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # ---------- Basic / happy path cases ----------

    def test_normal_paragraph_returns_one_minute(self):
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_long_post_450_words_returns_three_minutes(self):
        body = "word " * 450
        assert get_reading_duration(body) == 3

    def test_exactly_200_words_returns_one_minute(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_exactly_201_words_returns_two_minutes(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_exactly_400_words_returns_two_minutes(self):
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_exactly_401_words_returns_three_minutes(self):
        body = "word " * 401
        assert get_reading_duration(body) == 3

    def test_single_word_returns_one_minute(self):
        assert get_reading_duration("hello") == 1

    def test_two_hundred_words_exact_boundary(self):
        words = " ".join(["word"] * 200)
        assert get_reading_duration(words) == 1

    def test_thousand_words_returns_five_minutes(self):
        body = "word " * 1000
        assert get_reading_duration(body) == 5

    # ---------- Edge cases ----------

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_whitespace_with_tabs_and_newlines_returns_one(self):
        assert get_reading_duration("\t\n   \n\t") == 1

    def test_single_character_returns_one(self):
        assert get_reading_duration("a") == 1

    def test_very_short_word_list_returns_one(self):
        assert get_reading_duration("one two three") == 1

    # ---------- Whitespace handling ----------

    def test_multiple_spaces_between_words(self):
        body = "word1     word2     word3"
        assert get_reading_duration(body) == 1

    def test_newlines_and_tabs_as_separators(self):
        body = "word1\nword2\tword3\r\nword4"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        body = "   word1 word2 word3   "
        assert get_reading_duration(body) == 1

    def test_mixed_whitespace_large_text(self):
        body = ("word\n" * 300) + ("word\t" * 150)
        # total 450 words
        assert get_reading_duration(body) == 3

    # ---------- Non-latin / unicode text ----------

    def test_non_latin_chinese_characters(self):
        # Chinese text without spaces counts as a single "word" via split()
        body = "这是一个测试博客文章的内容"
        assert get_reading_duration(body) == 1

    def test_non_latin_chinese_with_spaces(self):
        body = "这 是 一 个 测试 博客 文章"
        assert get_reading_duration(body) == 1

    def test_mixed_latin_and_non_latin_text(self):
        body = "Hello 世界 this is a test 测试文本"
        assert get_reading_duration(body) == 1

    def test_emoji_and_special_characters(self):
        body = "😀 😃 😄 😁 " * 300
        assert get_reading_duration(body) == 2

    # ---------- Punctuation handling ----------

    def test_punctuation_does_not_break_word_count(self):
        body = "Hello, world! This is a test. Isn't it great?"
        # 9 whitespace-separated tokens
        assert get_reading_duration(body) == 1

    def test_words_with_hyphens_and_apostrophes(self):
        body = "well-known don't can't state-of-the-art"
        assert get_reading_duration(body) == 1

    # ---------- Return type validation ----------

    def test_return_type_is_int(self):
        result = get_reading_duration("some text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_large_input(self):
        result = get_reading_duration("word " * 10000)
        assert isinstance(result, int)

    # ---------- Minimum value guarantee ----------

    @pytest.mark.parametrize("body", ["", " ", "\t", "\n", "   \n\t  "])
    def test_minimum_return_value_is_always_one(self, body):
        assert get_reading_duration(body) == 1

    # ---------- Large scale / performance-related correctness ----------

    def test_very_large_word_count(self):
        body = "word " * 20000
        # 20000 / 200 = 100
        assert get_reading_duration(body) == 100

    def test_large_word_count_with_remainder_rounds_up(self):
        body = "word " * 20001
        assert get_reading_duration(body) == 101

    # ---------- Parametrized comprehensive checks ----------

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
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
            (800, 4),
            (1000, 5),
        ],
    )
    def test_word_count_to_minutes_mapping(self, word_count, expected_minutes):
        body = " ".join(["word"] * word_count)
        assert get_reading_duration(body) == expected_minutes

    # ---------- Numeric and symbol content ----------

    def test_body_with_numbers(self):
        body = "123 456 789 " * 100
        # 300 words
        assert get_reading_duration(body) == 2

    def test_body_with_only_symbols(self):
        body = "@ # $ % ^ & * ( )"
        assert get_reading_duration(body) == 1
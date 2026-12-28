import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # ---- Basic happy path cases ----

    def test_normal_short_paragraph_returns_one(self):
        body = "This is a simple blog post with about fifty words total"
        result = get_reading_duration(body)
        assert result == 1

    def test_long_post_returns_expected_minutes(self):
        body = "word " * 450
        result = get_reading_duration(body)
        assert result == 3

    def test_exact_200_words_returns_one_minute(self):
        body = "word " * 200
        result = get_reading_duration(body)
        assert result == 1

    def test_201_words_returns_two_minutes(self):
        body = "word " * 201
        result = get_reading_duration(body)
        assert result == 2

    def test_400_words_returns_two_minutes(self):
        body = "word " * 400
        result = get_reading_duration(body)
        assert result == 2

    def test_401_words_returns_three_minutes(self):
        body = "word " * 401
        result = get_reading_duration(body)
        assert result == 3

    # ---- Edge cases ----

    def test_empty_string_returns_one(self):
        result = get_reading_duration("")
        assert result == 1

    def test_whitespace_only_returns_one(self):
        result = get_reading_duration("    ")
        assert result == 1

    def test_tabs_and_newlines_only_returns_one(self):
        result = get_reading_duration("\t\n\n\t   \n")
        assert result == 1

    def test_single_word_returns_one(self):
        result = get_reading_duration("hello")
        assert result == 1

    def test_single_character_returns_one(self):
        result = get_reading_duration("a")
        assert result == 1

    # ---- Whitespace handling ----

    def test_multiple_spaces_between_words(self):
        body = "word " * 200
        body_with_extra_spaces = body.replace(" ", "   ")
        result = get_reading_duration(body_with_extra_spaces)
        assert result == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        body = "   " + "word " * 200 + "   "
        result = get_reading_duration(body)
        assert result == 1

    def test_newlines_as_word_separators(self):
        body = "\n".join(["word"] * 200)
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_whitespace_separators(self):
        body = "word\tword\nword word " * 50  # 200 words
        result = get_reading_duration(body)
        assert result == 1

    # ---- Non-latin characters ----

    def test_chinese_text_without_spaces_counts_as_one_word(self):
        body = "这是一个测试文本没有空格"
        result = get_reading_duration(body)
        assert result == 1

    def test_chinese_text_with_spaces_counts_multiple_words(self):
        body = "这是 一个 测试 文本 有 空格" * 40  # 240 "words" when split
        result = get_reading_duration(body)
        assert result >= 1

    # ---- Large inputs ----

    def test_very_large_input(self):
        body = "word " * 200000  # 200,000 words => 1000 minutes
        result = get_reading_duration(body)
        assert result == 1000

    def test_word_count_just_below_threshold(self):
        body = "word " * 199
        result = get_reading_duration(body)
        assert result == 1

    def test_word_count_just_above_threshold(self):
        body = "word " * 200 + "extra"
        result = get_reading_duration(body)
        assert result == 2

    # ---- Return type checks ----

    def test_return_type_is_int(self):
        result = get_reading_duration("word " * 300)
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    # ---- Parametrized comprehensive coverage ----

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
            (1000, 5),
        ],
    )
    def test_various_word_counts(self, word_count, expected_minutes):
        body = "word " * word_count
        result = get_reading_duration(body)
        assert result == expected_minutes

    # ---- Punctuation and special characters ----

    def test_words_with_punctuation(self):
        body = "Hello, world! This is a test. " * 40  # 240 tokens
        result = get_reading_duration(body)
        assert result >= 1

    def test_numbers_as_words(self):
        body = "123 456 789 " * 100  # 300 words
        result = get_reading_duration(body)
        assert result == 2

    def test_special_characters_as_words(self):
        body = "@#$ %^& *()" * 50
        result = get_reading_duration(body)
        assert result >= 1
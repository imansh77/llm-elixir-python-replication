import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    # --- Basic / happy path cases ---

    def test_empty_string_returns_1(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_1(self):
        assert get_reading_duration("    ") == 1

    def test_single_word_returns_1(self):
        assert get_reading_duration("hello") == 1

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

    def test_1000_words_returns_5(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    # --- Whitespace handling ---

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_tabs_and_newlines_as_separators(self):
        text = "word1\tword2\nword3\r\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_newline_separated_words(self):
        text = "\n".join(["word"] * 250)
        assert get_reading_duration(text) == 2

    def test_mixed_whitespace_large_text(self):
        words = ["word"] * 450
        text = "\t".join(words)
        assert get_reading_duration(text) == 3

    # --- Non-latin / unicode characters ---

    def test_non_latin_characters_no_spaces(self):
        # Chinese text with no whitespace - counted as a single "word"
        text = "这是一个测试博客文章的内容"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        text = "这是 一个 测试 博客 文章"
        assert get_reading_duration(text) == 1

    def test_mixed_latin_and_non_latin(self):
        text = "Hello 世界 this 是 a 测试"
        assert get_reading_duration(text) == 1

    def test_emoji_content(self):
        text = "😀 😃 😄 😁 😆"
        assert get_reading_duration(text) == 1

    # --- Return type checks ---

    def test_return_type_is_int(self):
        result = get_reading_duration("some words here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)

    # --- Minimum value guarantee ---

    def test_minimum_value_never_below_1(self):
        for text in ["", "   ", "\t\n", "a", "one two three"]:
            assert get_reading_duration(text) >= 1

    # --- Boundary conditions around rounding ---

    def test_199_words_rounds_up_to_1(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_1_word_more_than_multiple_of_200(self):
        text = "word " * 801
        assert get_reading_duration(text) == 5

    # --- Punctuation and special characters treated as part of words ---

    def test_punctuation_attached_to_words(self):
        text = "Hello, world! This is a test."
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = " ".join(str(i) for i in range(250))
        assert get_reading_duration(text) == 2

    # --- Large-scale stress test ---

    def test_very_large_text(self):
        text = "word " * 20000
        expected = 100  # 20000 / 200
        assert get_reading_duration(text) == expected

    def test_very_large_text_with_remainder(self):
        text = "word " * 20001
        expected = 101  # ceil(20001/200)
        assert get_reading_duration(text) == expected
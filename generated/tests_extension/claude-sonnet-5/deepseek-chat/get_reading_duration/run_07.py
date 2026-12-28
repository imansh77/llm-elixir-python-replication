import pytest
from implementation import get_reading_duration


class TestGetReadingDurationEdgeCases:
    """Tests for edge cases as specified in the known edge cases section."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_whitespace_only_with_tabs_and_newlines_returns_one(self):
        assert get_reading_duration("\t\n  \n\t") == 1

    def test_single_space_returns_one(self):
        assert get_reading_duration(" ") == 1


class TestGetReadingDurationNormalCases:
    """Tests for typical use cases."""

    def test_short_paragraph_returns_one(self):
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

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

    def test_1000_words_returns_five(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5


class TestGetReadingDurationBoundaryValues:
    """Tests for boundary conditions around the 200 words-per-minute rate."""

    def test_199_words_returns_one(self):
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_200_words_exactly_returns_one(self):
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_1_word_over_boundary_returns_next_minute(self):
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_600_words_returns_three(self):
        text = "word " * 600
        assert get_reading_duration(text) == 3


class TestGetReadingDurationWhitespaceHandling:
    """Tests for various whitespace scenarios in word splitting."""

    def test_multiple_spaces_between_words(self):
        text = "word    word    word"
        assert get_reading_duration(text) == 1

    def test_newlines_as_separators(self):
        text = "word\nword\nword"
        assert get_reading_duration(text) == 1

    def test_tabs_as_separators(self):
        text = "word\tword\tword"
        assert get_reading_duration(text) == 1

    def test_mixed_whitespace_separators(self):
        text = "word\n\tword   word\nword"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word word word   "
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace_does_not_add_words(self):
        text = "   " + ("word " * 200) + "   "
        assert get_reading_duration(text) == 1


class TestGetReadingDurationSpecialCharacters:
    """Tests for handling special characters and non-latin text."""

    def test_non_latin_characters_chinese(self):
        # Chinese text without spaces is treated as a single "word" via split()
        text = "这是一个测试博客文章的内容"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        text = "这是 一个 测试 博客 文章 的 内容"
        assert get_reading_duration(text) == 1

    def test_mixed_latin_and_non_latin(self):
        text = "Hello 世界 this is a test 测试"
        assert get_reading_duration(text) == 1

    def test_punctuation_heavy_text(self):
        text = "Hello, world! This... is a test; with: punctuation. Right?"
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "1 2 3 4 5 6 7 8 9 10"
        assert get_reading_duration(text) == 1

    def test_emoji_and_symbols(self):
        text = "😀 😃 😄 word word word $$$ %%%"
        assert get_reading_duration(text) == 1


class TestGetReadingDurationReturnType:
    """Tests to ensure the return type is always an integer."""

    def test_return_type_is_int_for_empty_string(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("This is a test sentence.")
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        result = get_reading_duration("word " * 1000)
        assert isinstance(result, int)


class TestGetReadingDurationMinimumValue:
    """Tests ensuring the minimum reading duration is always 1."""

    def test_never_returns_zero_for_empty(self):
        assert get_reading_duration("") >= 1

    def test_never_returns_zero_for_single_char(self):
        assert get_reading_duration("a") >= 1

    def test_never_returns_negative(self):
        assert get_reading_duration("") > 0
        assert get_reading_duration("word " * 1000) > 0


class TestGetReadingDurationLargeInputs:
    """Tests for handling large volumes of text."""

    def test_very_large_word_count(self):
        text = "word " * 20000
        # 20000 / 200 = 100
        assert get_reading_duration(text) == 100

    def test_very_large_word_count_with_remainder(self):
        text = "word " * 20001
        assert get_reading_duration(text) == 101

    def test_ten_thousand_words(self):
        text = "word " * 10000
        assert get_reading_duration(text) == 50


class TestGetReadingDurationRealisticContent:
    """Tests using realistic blog-post-like content."""

    def test_realistic_short_post(self):
        text = (
            "Welcome to my blog. Today I want to talk about the importance "
            "of writing clear and concise content for your readers."
        )
        assert get_reading_duration(text) == 1

    def test_realistic_medium_post(self):
        paragraph = "This is a sentence with exactly eight words here. " * 50
        # 9 words * 50 = 450 words
        assert get_reading_duration(paragraph) == 3

    def test_single_character_words(self):
        text = "a " * 200
        assert get_reading_duration(text) == 1

    def test_single_character_words_over_limit(self):
        text = "a " * 201
        assert get_reading_duration(text) == 2
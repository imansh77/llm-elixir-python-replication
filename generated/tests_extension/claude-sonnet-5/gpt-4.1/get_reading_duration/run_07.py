import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    def test_empty_string_returns_1(self):
        """An empty string should return 1 minute."""
        assert get_reading_duration("") == 1

    def test_whitespace_only_string_returns_1(self):
        """A string with only whitespace should return 1 minute."""
        assert get_reading_duration("    ") == 1

    def test_whitespace_variants_return_1(self):
        """Various whitespace-only strings should return 1 minute."""
        assert get_reading_duration("\t\t\t") == 1
        assert get_reading_duration("\n\n\n") == 1
        assert get_reading_duration("   \n\t  ") == 1

    def test_single_word_returns_1(self):
        """A single word should return the minimum of 1 minute."""
        assert get_reading_duration("hello") == 1

    def test_short_paragraph_returns_1(self):
        """A short paragraph (under 200 words) should return 1 minute."""
        text = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(text) == 1

    def test_exactly_200_words_returns_1(self):
        """Exactly 200 words should round up to 1 minute."""
        text = "word " * 200
        assert get_reading_duration(text) == 1

    def test_201_words_returns_2(self):
        """201 words should round up to 2 minutes."""
        text = "word " * 201
        assert get_reading_duration(text) == 2

    def test_400_words_returns_2(self):
        """Exactly 400 words should return 2 minutes."""
        text = "word " * 400
        assert get_reading_duration(text) == 2

    def test_450_words_returns_3(self):
        """450 words should round up to 3 minutes."""
        text = "word " * 450
        assert get_reading_duration(text) == 3

    def test_401_words_returns_3(self):
        """401 words should round up to 3 minutes."""
        text = "word " * 401
        assert get_reading_duration(text) == 3

    def test_1000_words_returns_5(self):
        """1000 words should return exactly 5 minutes."""
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    def test_999_words_returns_5(self):
        """999 words should round up to 5 minutes."""
        text = "word " * 999
        assert get_reading_duration(text) == 5

    def test_large_word_count(self):
        """Very large word counts should scale appropriately."""
        text = "word " * 10000
        assert get_reading_duration(text) == 50

    def test_words_with_multiple_spaces(self):
        """Multiple spaces between words should not affect word count."""
        text = "word " * 200
        text_extra_spaces = "word     " * 200
        assert get_reading_duration(text) == get_reading_duration(text_extra_spaces)

    def test_words_with_newlines_and_tabs(self):
        """Words separated by newlines/tabs should still be counted correctly."""
        text = "word\nword\tword\nword " * 50  # 200 words
        assert get_reading_duration(text) == 1

    def test_words_with_leading_trailing_whitespace(self):
        """Leading/trailing whitespace should not affect word count."""
        text = "   " + ("word " * 200) + "   "
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_chinese(self):
        """Chinese text without spaces is counted as a single 'word' via split()."""
        text = "这是一个测试博客文章的内容"
        # Whitespace splitting treats this as one word (no spaces)
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        """Chinese text with spaces should count as multiple words."""
        text = "这 是 一个 测试 博客 文章 的 内容"
        words = text.split()
        expected = max(1, -(-len(words) // 200))
        assert get_reading_duration(text) == expected

    def test_mixed_language_text(self):
        """Mixed language text should still be counted by whitespace splitting."""
        text = "Hello 世界 this is 测试 text"
        words = text.split()
        expected = max(1, -(-len(words) // 200))
        assert get_reading_duration(text) == expected

    def test_punctuation_does_not_break_words(self):
        """Punctuation attached to words should not increase word count."""
        text = "Hello, world! This is a test."
        assert get_reading_duration(text) == 1

    def test_return_type_is_int(self):
        """The function should always return an int."""
        result = get_reading_duration("some text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty(self):
        """The function should return an int even for empty input."""
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_never_returns_less_than_1(self):
        """The function should never return less than 1, regardless of input."""
        test_cases = ["", "   ", "a", "word " * 5, "word " * 199]
        for case in test_cases:
            assert get_reading_duration(case) >= 1

    def test_result_is_always_positive_integer(self):
        """Result should always be a positive integer for various inputs."""
        test_cases = ["", "hello world", "word " * 1000, "\n\t  "]
        for case in test_cases:
            result = get_reading_duration(case)
            assert isinstance(result, int)
            assert result > 0

    def test_boundary_just_under_multiple_of_200(self):
        """199 words should round up to 1 minute."""
        text = "word " * 199
        assert get_reading_duration(text) == 1

    def test_boundary_just_over_multiple_of_200(self):
        """601 words should round up to 4 minutes."""
        text = "word " * 601
        assert get_reading_duration(text) == 4

    def test_single_character_words(self):
        """Single character words separated by spaces should count correctly."""
        text = "a " * 200
        assert get_reading_duration(text) == 1

    def test_very_long_single_word(self):
        """A single very long word (no spaces) should count as 1 word."""
        text = "a" * 10000
        assert get_reading_duration(text) == 1

    def test_newline_only_string(self):
        """A string with only newlines should return 1 minute."""
        assert get_reading_duration("\n\n\n\n") == 1

    def test_tab_only_string(self):
        """A string with only tabs should return 1 minute."""
        assert get_reading_duration("\t\t\t\t") == 1

    def test_numbers_as_words(self):
        """Numeric tokens should be counted as words."""
        text = "123 456 789 " * 70  # 210 words
        assert get_reading_duration(text) == 2

    def test_consistent_results_for_same_input(self):
        """The function should be deterministic for the same input."""
        text = "This is a test of consistency."
        result1 = get_reading_duration(text)
        result2 = get_reading_duration(text)
        assert result1 == result2
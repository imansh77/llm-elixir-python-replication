import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for get_reading_duration function."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_whitespace_variety_returns_one(self):
        assert get_reading_duration("\t\n   \n\t") == 1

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

    def test_1000_words_returns_five(self):
        text = "word " * 1000
        assert get_reading_duration(text) == 5

    def test_large_word_count(self):
        text = "word " * 20000
        assert get_reading_duration(text) == 100

    def test_non_latin_characters_chinese(self):
        # Chinese text without spaces is treated as a single "word"
        text = "这是一个测试博客文章的内容"
        assert get_reading_duration(text) == 1

    def test_non_latin_characters_with_spaces(self):
        text = "这是 一个 测试 博客 文章 的 内容"
        assert get_reading_duration(text) == 1

    def test_multiple_spaces_between_words(self):
        text = "word1     word2     word3"
        assert get_reading_duration(text) == 1

    def test_newlines_and_tabs_as_separators(self):
        text = "word1\nword2\tword3\nword4"
        assert get_reading_duration(text) == 1

    def test_leading_and_trailing_whitespace(self):
        text = "   word1 word2 word3   "
        assert get_reading_duration(text) == 1

    def test_return_type_is_int(self):
        result = get_reading_duration("some text here")
        assert isinstance(result, int)

    def test_return_type_is_int_for_empty(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_single_character_string(self):
        assert get_reading_duration("a") == 1

    def test_punctuation_only(self):
        assert get_reading_duration("!!! ??? ...") == 1

    def test_mixed_punctuation_and_words(self):
        text = "Hello, world! This is a test."
        assert get_reading_duration(text) == 1

    def test_numbers_as_words(self):
        text = "123 456 789 " * 100
        assert get_reading_duration(text) == 2

    @pytest.mark.parametrize("word_count,expected", [
        (1, 1),
        (199, 1),
        (200, 1),
        (200, 1),
        (201, 2),
        (399, 2),
        (400, 2),
        (401, 3),
        (599, 3),
        (600, 3),
        (601, 4),
        (800, 4),
        (999, 5),
        (1000, 5),
    ])
    def test_parametrized_word_counts(self, word_count, expected):
        text = "word " * word_count
        assert get_reading_duration(text) == expected

    def test_very_long_single_word(self):
        text = "a" * 10000
        assert get_reading_duration(text) == 1

    def test_only_newlines(self):
        assert get_reading_duration("\n\n\n\n") == 1

    def test_only_tabs(self):
        assert get_reading_duration("\t\t\t") == 1

    def test_mixed_whitespace_types(self):
        assert get_reading_duration(" \t \n \t\n ") == 1

    def test_words_with_hyphens_counted_as_single_word(self):
        text = "well-known state-of-the-art " * 100
        assert get_reading_duration(text) == 1

    def test_realistic_blog_post_short(self):
        text = ("Welcome to our blog. Today we will discuss the importance "
                "of testing software applications thoroughly.")
        assert get_reading_duration(text) == 1

    def test_realistic_blog_post_long(self):
        paragraph = "This is a sentence with exactly eight words here. " * 50
        # 9 words per repetition * 50 = 450 words
        assert get_reading_duration(paragraph) == 3

    def test_consistency_repeated_calls(self):
        text = "word " * 300
        result1 = get_reading_duration(text)
        result2 = get_reading_duration(text)
        assert result1 == result2 == 2
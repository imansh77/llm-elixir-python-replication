"""Tests for the get_reading_duration function."""

import pytest

from implementation import get_reading_duration


class TestGetReadingDurationBasic:
    """Basic happy-path tests."""

    def test_empty_string_returns_one(self):
        assert get_reading_duration("") == 1

    def test_short_paragraph_returns_one(self):
        body = "This is a simple blog post with about fifty words total"
        assert get_reading_duration(body) == 1

    def test_exactly_200_words_returns_one(self):
        body = "word " * 200
        assert get_reading_duration(body) == 1

    def test_201_words_returns_two(self):
        body = "word " * 201
        assert get_reading_duration(body) == 2

    def test_400_words_returns_two(self):
        body = "word " * 400
        assert get_reading_duration(body) == 2

    def test_401_words_returns_three(self):
        body = "word " * 401
        assert get_reading_duration(body) == 3

    def test_450_words_returns_three(self):
        assert get_reading_duration("word " * 450) == 3

    def test_600_words_returns_three(self):
        body = "word " * 600
        assert get_reading_duration(body) == 3

    def test_601_words_returns_four(self):
        body = "word " * 601
        assert get_reading_duration(body) == 4


class TestGetReadingDurationWhitespace:
    """Tests around whitespace-only or whitespace-heavy inputs."""

    def test_whitespace_only_string_returns_one(self):
        assert get_reading_duration("    ") == 1

    def test_tabs_and_newlines_only_returns_one(self):
        assert get_reading_duration("\t\n\n\t   ") == 1

    def test_excessive_whitespace_between_words(self):
        body = "word1" + " " * 50 + "word2"
        assert get_reading_duration(body) == 1

    def test_leading_and_trailing_whitespace_ignored(self):
        body = "   " + "word " * 200 + "   "
        assert get_reading_duration(body) == 1

    def test_newlines_as_separators(self):
        body = "\n".join(["word"] * 250)
        assert get_reading_duration(body) == 2


class TestGetReadingDurationEdgeCases:
    """Edge cases including special characters and unusual inputs."""

    def test_single_word_returns_one(self):
        assert get_reading_duration("hello") == 1

    def test_single_character_returns_one(self):
        assert get_reading_duration("a") == 1

    def test_none_like_falsy_but_valid_string(self):
        # Falsy string ("") already covered, but ensure no crash on "0"
        assert get_reading_duration("0") == 1

    def test_non_latin_characters_no_spaces(self):
        # Chinese text with no whitespace counts as a single "word"
        body = "这是一个测试博客文章的内容用于阅读时间估算"
        assert get_reading_duration(body) == 1

    def test_non_latin_characters_with_spaces(self):
        body = " ".join(["测试"] * 300)
        assert get_reading_duration(body) == 2

    def test_mixed_latin_and_non_latin(self):
        body = "hello 世界 " * 300
        assert get_reading_duration(body) == 3

    def test_punctuation_heavy_text(self):
        body = "word, word. word! word? word; word: " * 40
        # each "word," etc counts as one token; 6 tokens * 40 = 240 words
        assert get_reading_duration(body) == 2

    def test_very_long_body(self):
        body = "word " * 200000
        assert get_reading_duration(body) == 1000

    def test_single_long_token_no_spaces(self):
        body = "a" * 10000
        assert get_reading_duration(body) == 1


class TestGetReadingDurationReturnType:
    """Ensure the function always returns an int."""

    def test_return_type_is_int_for_empty(self):
        result = get_reading_duration("")
        assert isinstance(result, int)

    def test_return_type_is_int_for_normal_text(self):
        result = get_reading_duration("word " * 500)
        assert isinstance(result, int)

    def test_return_value_never_below_one(self):
        for body in ["", "   ", "\n\t", "word"]:
            assert get_reading_duration(body) >= 1


class TestGetReadingDurationParametrized:
    """Parametrized tests covering a range of word counts."""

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
            (599, 3),
            (600, 3),
            (601, 4),
            (1000, 5),
            (2000, 10),
        ],
    )
    def test_word_count_to_minutes(self, word_count, expected_minutes):
        body = "word " * word_count
        assert get_reading_duration(body) == expected_minutes
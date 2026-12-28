import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Tests for the get_reading_duration function."""

    # --- Basic / happy path tests ---

    def test_normal_paragraph_returns_one_minute(self):
        body = "This is a simple blog post with about fifty words total ..."
        assert get_reading_duration(body) == 1

    def test_long_post_returns_three_minutes(self):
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

    # --- Edge cases ---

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

    # --- Non-latin / unicode text ---

    def test_chinese_text_counts_as_single_token(self):
        # No whitespace between characters, so it's treated as one "word".
        body = "这是一个测试博客文章的内容"
        assert get_reading_duration(body) == 1

    def test_chinese_text_with_spaces(self):
        body = "这 是 一 个 测 试" * 50  # repeated tokens with spaces
        result = get_reading_duration(body)
        assert isinstance(result, int)
        assert result >= 1

    def test_mixed_latin_and_non_latin_text(self):
        body = "Hello 世界 this is a test 测试 of mixed content"
        assert get_reading_duration(body) == 1

    # --- Whitespace variations ---

    def test_multiple_spaces_between_words(self):
        body = "word " * 200
        body_with_extra_spaces = "   " + body.replace(" ", "    ") + "   "
        assert get_reading_duration(body_with_extra_spaces) == 1

    def test_newlines_as_separators(self):
        body = "\n".join(["word"] * 200)
        assert get_reading_duration(body) == 1

    def test_tabs_as_separators(self):
        body = "\t".join(["word"] * 250)
        assert get_reading_duration(body) == 2

    # --- Large input ---

    def test_very_long_text_returns_correct_minutes(self):
        body = "word " * 2000
        assert get_reading_duration(body) == 10

    def test_extremely_large_text_returns_correct_minutes(self):
        body = "word " * 1_000_000
        assert get_reading_duration(body) == 5000

    # --- Return type checks ---

    def test_return_type_is_int(self):
        assert isinstance(get_reading_duration("some words here"), int)

    def test_return_type_is_int_for_empty_string(self):
        assert isinstance(get_reading_duration(""), int)

    def test_return_value_never_less_than_one(self):
        for text in ["", " ", "\n", "\t", "word", "a b c"]:
            assert get_reading_duration(text) >= 1

    # --- Parametrized tests for coverage of boundary values ---

    @pytest.mark.parametrize(
        "word_count, expected_minutes",
        [
            (0, 1),
            (1, 1),
            (199, 1),
            (200, 1),
            (201, 2),
            (399, 2),
            (400, 2),
            (401, 3),
            (600, 3),
            (601, 4),
        ],
    )
    def test_word_count_boundaries(self, word_count, expected_minutes):
        body = "word " * word_count
        assert get_reading_duration(body) == expected_minutes

    # --- Punctuation-heavy text ---

    def test_text_with_punctuation(self):
        body = "Hello, world! This is a test. " * 40
        result = get_reading_duration(body)
        assert isinstance(result, int)
        assert result >= 1

    def test_text_with_only_punctuation(self):
        body = "!!! ??? ... ,,, ;;;"
        assert get_reading_duration(body) == 1
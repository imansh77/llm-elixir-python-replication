import pytest
from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    def test_empty_string_returns_one(self):
        # AAA: Setup
        body = ""
        # Action
        result = get_reading_duration(body)
        # Verify
        assert result == 1

    def test_whitespace_only_returns_one(self):
        body = "    "
        result = get_reading_duration(body)
        assert result == 1

    def test_multiple_whitespace_types_returns_one(self):
        body = "\t\n\r   \n"
        result = get_reading_duration(body)
        assert result == 1

    def test_normal_short_paragraph_returns_one(self):
        body = "This is a simple blog post with about fifty words total for this test case here"
        result = get_reading_duration(body)
        assert result == 1

    def test_exactly_200_words_returns_one(self):
        body = "word " * 200
        result = get_reading_duration(body)
        assert result == 1

    def test_201_words_returns_two(self):
        body = "word " * 201
        result = get_reading_duration(body)
        assert result == 2

    def test_400_words_returns_two(self):
        body = "word " * 400
        result = get_reading_duration(body)
        assert result == 2

    def test_401_words_returns_three(self):
        body = "word " * 401
        result = get_reading_duration(body)
        assert result == 3

    def test_450_words_returns_three(self):
        body = "word " * 450
        result = get_reading_duration(body)
        assert result == 3

    def test_single_word_returns_one(self):
        body = "hello"
        result = get_reading_duration(body)
        assert result == 1

    def test_exactly_one_word_over_boundary(self):
        body = "word " * 199
        result = get_reading_duration(body)
        assert result == 1

    def test_large_word_count(self):
        body = "word " * 2000
        result = get_reading_duration(body)
        assert result == 10

    def test_non_latin_characters_chinese(self):
        body = "这是一个测试字符串用于检查非拉丁字符的处理方式"
        result = get_reading_duration(body)
        assert result == 1

    def test_non_latin_characters_with_spaces(self):
        body = "这是 一个 测试 字符串 用于 检查 非拉丁 字符 的 处理 方式"
        result = get_reading_duration(body)
        assert result >= 1

    def test_mixed_language_content(self):
        body = "Hello 世界 this is a mixed language test string"
        result = get_reading_duration(body)
        assert result == 1

    def test_words_with_multiple_spaces_between(self):
        body = "word    word    word    word    word"
        result = get_reading_duration(body)
        assert result == 1

    def test_words_with_newlines(self):
        body = "word\nword\nword\nword\nword"
        result = get_reading_duration(body)
        assert result == 1

    def test_words_with_tabs(self):
        body = "word\tword\tword\tword\tword"
        result = get_reading_duration(body)
        assert result == 1

    def test_returns_integer_type(self):
        body = "word " * 450
        result = get_reading_duration(body)
        assert isinstance(result, int)

    def test_returns_integer_type_for_empty_string(self):
        body = ""
        result = get_reading_duration(body)
        assert isinstance(result, int)

    def test_single_character_string(self):
        body = "a"
        result = get_reading_duration(body)
        assert result == 1

    def test_punctuation_only(self):
        body = "!!! ??? ... ,,, ;;;"
        result = get_reading_duration(body)
        assert result == 1

    def test_numbers_as_words(self):
        body = "123 456 789 " * 100
        result = get_reading_duration(body)
        assert result == 2

    def test_very_long_text(self):
        body = "word " * 10000
        result = get_reading_duration(body)
        assert result == 50

    def test_boundary_at_exactly_200(self):
        body = " ".join(["word"] * 200)
        result = get_reading_duration(body)
        assert result == 1

    def test_boundary_at_201_words(self):
        body = " ".join(["word"] * 201)
        result = get_reading_duration(body)
        assert result == 2

    def test_leading_and_trailing_whitespace(self):
        body = "   word word word   "
        result = get_reading_duration(body)
        assert result == 1

    def test_string_with_only_newlines(self):
        body = "\n\n\n\n\n"
        result = get_reading_duration(body)
        assert result == 1

    def test_realistic_blog_post_example(self):
        body = "This is a simple blog post with about fifty words total ..."
        result = get_reading_duration(body)
        assert result == 1

    def test_word_count_just_below_threshold(self):
        body = "word " * 399
        result = get_reading_duration(body)
        assert result == 2

    def test_word_count_just_above_threshold(self):
        body = "word " * 601
        result = get_reading_duration(body)
        assert result == 4

    @pytest.mark.parametrize("word_count,expected_minutes", [
        (1, 1),
        (100, 1),
        (200, 1),
        (201, 2),
        (400, 2),
        (401, 3),
        (600, 3),
        (601, 4),
        (800, 4),
        (801, 5),
        (1000, 5),
    ])
    def test_various_word_counts_parametrized(self, word_count, expected_minutes):
        body = "word " * word_count
        result = get_reading_duration(body)
        assert result == expected_minutes

    def test_single_very_long_word(self):
        body = "a" * 10000
        result = get_reading_duration(body)
        assert result == 1

    def test_special_characters_and_symbols(self):
        body = "@#$% ^&*( )_+-= " * 50
        result = get_reading_duration(body)
        assert result == 1

    def test_mixed_whitespace_characters(self):
        body = "word\t\nword \r\nword\n\tword"
        result = get_reading_duration(body)
        assert result == 1
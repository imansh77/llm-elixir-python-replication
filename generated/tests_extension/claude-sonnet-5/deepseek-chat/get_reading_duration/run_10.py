import math
import pytest

from implementation import get_reading_duration


class TestGetReadingDuration:
    """Test suite for get_reading_duration function."""

    def test_empty_string_returns_one(self):
        # Arrange
        body = ""

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_whitespace_only_returns_one(self):
        # Arrange
        body = "    "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_multiple_whitespace_types_returns_one(self):
        # Arrange
        body = "\t\n   \r\n  "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_short_normal_paragraph(self):
        # Arrange
        body = "This is a simple blog post with about fifty words total"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_long_post_450_words(self):
        # Arrange
        body = "word " * 450

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 3

    def test_exactly_200_words_returns_one(self):
        # Arrange
        body = "word " * 200

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_201_words_returns_two(self):
        # Arrange
        body = "word " * 201

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_exactly_400_words_returns_two(self):
        # Arrange
        body = "word " * 400

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_401_words_returns_three(self):
        # Arrange
        body = "word " * 401

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 3

    def test_single_word_returns_one(self):
        # Arrange
        body = "hello"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_single_character_returns_one(self):
        # Arrange
        body = "a"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_non_latin_chinese_text(self):
        # Arrange
        body = "这是一个测试博客文章的内容"

        # Act
        result = get_reading_duration(body)

        # Assert
        # Since there's no whitespace, this counts as a single "word"
        assert result == 1

    def test_non_latin_chinese_text_with_spaces(self):
        # Arrange
        body = "这是 一个 测试 博客 文章 的 内容"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_mixed_language_text(self):
        # Arrange
        body = "Hello 世界 this is a test 测试"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_leading_and_trailing_whitespace(self):
        # Arrange
        body = "   hello world   "

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_multiple_spaces_between_words(self):
        # Arrange
        body = "hello     world     foo"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_newlines_and_tabs_as_separators(self):
        # Arrange
        body = "hello\nworld\tfoo\r\nbar"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_very_large_word_count(self):
        # Arrange
        body = "word " * 10000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 50

    def test_word_count_just_under_multiple_of_200(self):
        # Arrange
        body = "word " * 199

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_word_count_just_over_multiple_of_200(self):
        # Arrange
        body = "word " * 601

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 4

    def test_return_type_is_int(self):
        # Arrange
        body = "some sample text here"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_return_type_is_int_for_long_text(self):
        # Arrange
        body = "word " * 1000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert isinstance(result, int)

    def test_result_never_below_one(self):
        # Arrange
        bodies = ["", " ", "\n", "\t", "a"]

        # Act & Assert
        for body in bodies:
            assert get_reading_duration(body) >= 1

    def test_single_long_word_counts_as_one_word(self):
        # Arrange
        body = "a" * 1000

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_punctuation_and_special_characters(self):
        # Arrange
        body = "Hello, world! This is a test... with punctuation?"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_numbers_as_words(self):
        # Arrange
        body = " ".join(str(i) for i in range(250))

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 2

    def test_consistency_with_manual_calculation(self):
        # Arrange
        word_count = 750
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        expected = max(math.ceil(word_count / 200), 1)
        assert result == expected

    @pytest.mark.parametrize(
        "word_count,expected_minutes",
        [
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
    def test_parametrized_word_counts(self, word_count, expected_minutes):
        # Arrange
        body = "word " * word_count

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == expected_minutes

    def test_only_newline_characters(self):
        # Arrange
        body = "\n\n\n\n"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_body_with_only_tabs(self):
        # Arrange
        body = "\t\t\t"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_realistic_blog_post_example(self):
        # Arrange
        body = (
            "This is a simple blog post with about fifty words total. "
            "It talks about various topics and includes some filler content "
            "to demonstrate how the reading duration function works with "
            "typical prose to make sure it estimates correctly for average length text."
        )

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1

    def test_body_with_unicode_emoji(self):
        # Arrange
        body = "Hello 😀 world 🎉 this is a test 🚀"

        # Act
        result = get_reading_duration(body)

        # Assert
        assert result == 1
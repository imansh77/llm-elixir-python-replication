import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    def test_empty_string(self):
        assert get_reading_duration("") == 1

    def test_whitespace_only(self):
        assert get_reading_duration("   \t\n  ") == 1

    def test_single_word(self):
        assert get_reading_duration("word") == 1

    def test_exactly_200_words(self):
        words = "word " * 200
        assert get_reading_duration(words) == 1

    def test_201_words(self):
        words = "word " * 201
        assert get_reading_duration(words) == 2

    def test_399_words(self):
        words = "word " * 399
        assert get_reading_duration(words) == 2

    def test_400_words(self):
        words = "word " * 400
        assert get_reading_duration(words) == 2

    def test_long_post(self):
        words = "word " * 450
        assert get_reading_duration(words) == 3

    def test_multiline_input(self):
        body = """
        This is a multiline input.
        It should be processed the same as a single-line input.
        """
        expected_word_count = len(body.split())
        expected_result = max(1, (expected_word_count + 199) // 200)
        assert get_reading_duration(body) == expected_result

    def test_non_english_characters(self):
        body = "中文 测试 应该 被 正确 计数"
        assert get_reading_duration(body) == 1

    def test_mixed_content(self):
        body = "Mixed content 123 !@# $%^ &*()\nWith new lines\tand tabs"
        expected_word_count = len(body.split())
        expected_result = max(1, (expected_word_count + 199) // 200)
        assert get_reading_duration(body) == expected_result
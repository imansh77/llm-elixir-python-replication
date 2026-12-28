# test_get_reading_duration.py

import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("", 1),  # Empty string
            ("    ", 1),  # Only whitespace
            ("\n\t  \n", 1),  # Whitespace with newlines and tabs
            ("word", 1),  # Single word
            ("two words", 1),  # Two words
            ("word " * 199, 1),  # 199 words, just under 1 minute
            ("word " * 200, 1),  # Exactly 200 words, 1 minute
            ("word " * 201, 2),  # 201 words, just over 1 minute
            ("word " * 400, 2),  # 400 words, exactly 2 minutes
            ("word " * 401, 3),  # 401 words, just over 2 minutes
            ("word " * 450, 3),  # 450 words, 3 minutes
            ("word " * 600, 3),  # 600 words, exactly 3 minutes
            ("word " * 601, 4),  # 601 words, just over 3 minutes
        ]
    )
    def test_various_word_counts(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_long_text_exact_multiple_of_reading_speed(self):
        # Arrange
        body = "word " * 1000  # 1000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 5

    def test_long_text_not_exact_multiple(self):
        # Arrange
        body = "word " * 999  # 999 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 5  # (999+199)//200 = 5

    @pytest.mark.parametrize(
        "body,expected",
        [
            ("这是一个中文测试。", 1),  # Chinese text, no spaces
            ("这是 一个 中文 测试。", 1),  # Chinese text with spaces (4 words)
            ("こんにちは 世界", 1),  # Japanese with space (2 words)
            ("Привет мир", 1),  # Cyrillic with space (2 words)
            ("word\nword\tword", 1),  # Words separated by newline and tab
        ]
    )
    def test_non_latin_and_special_whitespace(self, body, expected):
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == expected

    def test_mixed_content(self):
        # Arrange
        body = "Hello, 世界! This is a test. 这是一个测试。word\nword\tword"
        # Act
        result = get_reading_duration(body)
        # Assert
        # Should count 10 words: ['Hello,', '世界!', 'This', 'is', 'a', 'test.', '这是一个测试。', 'word', 'word', 'word']
        assert get_reading_duration(body) == 1

    def test_minimum_duration_enforced(self):
        # Arrange
        body = ""
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 1

    def test_large_input(self):
        # Arrange
        body = "word " * 100_000  # 100,000 words
        # Act
        result = get_reading_duration(body)
        # Assert
        assert result == 500
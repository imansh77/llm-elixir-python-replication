import pytest
from implementation import get_reading_duration

class TestGetReadingDuration:
    @pytest.mark.parametrize(
        "body,expected",
        [
            ("This is a simple blog post with about fifty words total ...", 1),
            ("word " * 450, 3),
            ("", 1),
            ("    ", 1),
            ("word", 1),
            ("a " * 199 + "b", 1),
            ("a " * 200 + "b", 2),
            ("日本語 でも 動く？", 1),
        ],
    )
    def test_word_count_variations(self, body, expected):
        assert get_reading_duration(body) == expected
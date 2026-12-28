import pytest
from implementation import get_reading_duration


@pytest.mark.parametrize(
    "body,expected",
    [
        ("This is a simple blog post with about fifty words total ...", 1),
        ("word " * 450, 3),
        ("", 1),
        ("    ", 1),
        ("word", 1),
        ("word " * 200, 1),
        ("word " * 201, 2),
        ("word " * 400, 2),
        ("word " * 401, 3),
        ("\n".join(["word"] * 300), 2),
        ("这是一个中文测试文本", 1),
    ],
)
def test_get_reading_duration(body, expected):
    assert get_reading_duration(body) == expected


def test_get_reading_duration_with_multiple_spaces():
    body = "word    " * 100
    assert get_reading_duration(body) == 1


def test_get_reading_duration_with_tabs_and_newlines():
    body = "word\tword\nword" * 67
    assert get_reading_duration(body) == 1
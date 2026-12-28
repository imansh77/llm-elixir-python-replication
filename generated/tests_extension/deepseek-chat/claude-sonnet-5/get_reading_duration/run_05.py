import pytest
from implementation import get_reading_duration

def test_get_reading_duration_normal_paragraph():
    body = "This is a simple blog post with about fifty words total ..."
    assert get_reading_duration(body) == 1

def test_get_reading_duration_long_post():
    body = "word " * 450
    assert get_reading_duration(body) == 3

def test_get_reading_duration_empty_body():
    body = ""
    assert get_reading_duration(body) == 1

def test_get_reading_duration_excessive_whitespace():
    body = "    "
    assert get_reading_duration(body) == 1

def test_get_reading_duration_non_latin_characters():
    body = "这是一个简单的博客文章"
    assert get_reading_duration(body) == 1

def test_get_reading_duration_exact_word_count():
    body = "word " * 200
    assert get_reading_duration(body) == 1

def test_get_reading_duration_slightly_above_word_count():
    body = "word " * 201
    assert get_reading_duration(body) == 2

def test_get_reading_duration_minimum_word_count():
    body = "word"
    assert get_reading_duration(body) == 1

def test_get_reading_duration_large_word_count():
    body = "word " * 1000
    assert get_reading_duration(body) == 5
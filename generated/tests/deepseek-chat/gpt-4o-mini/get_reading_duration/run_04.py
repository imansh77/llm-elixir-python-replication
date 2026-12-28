import pytest
from implementation import get_reading_duration

def test_empty_string():
    assert get_reading_duration("") == 1

def test_whitespace_only():
    assert get_reading_duration("     ") == 1

def test_single_word():
    assert get_reading_duration("word") == 1

def test_exactly_200_words():
    assert get_reading_duration("word " * 199 + "word") == 1

def test_201_words():
    assert get_reading_duration("word " * 200 + "word") == 2

def test_long_post():
    assert get_reading_duration("word " * 450) == 3

def test_non_latin_characters():
    assert get_reading_duration("你好 世界") == 1

def test_mixed_languages():
    assert get_reading_duration("hello 你好 world") == 1

def test_multiple_spaces_between_words():
    assert get_reading_duration("word    word") == 1

def test_newlines_in_text():
    assert get_reading_duration("word\nword\nword") == 1

def test_tabs_in_text():
    assert get_reading_duration("word\tword\tword") == 1

def test_exactly_400_words():
    assert get_reading_duration("word " * 399 + "word") == 2

def test_401_words():
    assert get_reading_duration("word " * 400 + "word") == 3

def test_minimum_1_minute():
    assert get_reading_duration("a") == 1
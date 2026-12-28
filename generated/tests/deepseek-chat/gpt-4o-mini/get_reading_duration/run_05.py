import pytest
from implementation import get_reading_duration

def test_empty_string():
    assert get_reading_duration("") == 1

def test_whitespace_only():
    assert get_reading_duration("    ") == 1

def test_single_word():
    assert get_reading_duration("word") == 1

def test_exactly_200_words():
    body = "word " * 200
    assert get_reading_duration(body) == 1

def test_201_words():
    body = "word " * 201
    assert get_reading_duration(body) == 2

def test_399_words():
    body = "word " * 399
    assert get_reading_duration(body) == 2

def test_400_words():
    body = "word " * 400
    assert get_reading_duration(body) == 2

def test_long_post():
    body = "word " * 450
    assert get_reading_duration(body) == 3

def test_exactly_one_minute():
    body = "word " * 200
    assert get_reading_duration(body) == 1

def test_edge_case_199_words():
    body = "word " * 199
    assert get_reading_duration(body) == 1

def test_edge_case_200_words():
    body = "word " * 200
    assert get_reading_duration(body) == 1

def test_edge_case_201_words():
    body = "word " * 201
    assert get_reading_duration(body) == 2

def test_non_latin_characters():
    body = "これはテストです " * 50  # 50 Japanese words
    assert get_reading_duration(body) == 1

def test_mixed_languages():
    body = "This is a test 这是一个测试 これはテストです " * 50
    assert get_reading_duration(body) >= 1

def test_punctuation_counts_as_words():
    body = "word, word. word! word? word; word:"
    assert get_reading_duration(body) == 1

def test_multiple_spaces_between_words():
    body = "word   word    word"
    assert get_reading_duration(body) == 1

def test_numbers_as_words():
    body = "1 2 3 4 5 " * 40
    assert get_reading_duration(body) == 1

def test_newlines_do_not_affect_word_count():
    body = "word\nword\nword\nword\nword"
    assert get_reading_duration(body) == 1
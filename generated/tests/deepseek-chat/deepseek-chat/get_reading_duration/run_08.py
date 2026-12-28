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


def test_400_words():
    assert get_reading_duration("word " * 399 + "word") == 2


def test_450_words():
    assert get_reading_duration("word " * 450) == 3


def test_long_word_with_spaces():
    long_word = "a" * 1000
    assert get_reading_duration(f"{long_word} {long_word}") == 1


def test_non_latin_characters():
    assert get_reading_duration("漢字 漢字 漢字") == 1


def test_mixed_content():
    body = "This is a test. " * 50 + "Another test. " * 50 + "Final test. " * 100
    assert get_reading_duration(body) == 2
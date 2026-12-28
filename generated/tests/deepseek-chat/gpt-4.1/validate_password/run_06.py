import pytest
from implementation import validate_password

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_empty_string():
    result = validate_password('')
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password('Short1!')
    assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one upper case character"]})

def test_validate_password_too_long():
    long_password = 'a' * 73
    result = validate_password(long_password)
    assert result == ("error", {"password": ["should be at most 72 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

def test_validate_password_no_lowercase():
    result = validate_password('ALLUPPERCASE1!')
    assert result == ("error", {"password": ["at least one lower case character"]})

def test_validate_password_no_uppercase():
    result = validate_password('alllowercase1!')
    assert result == ("error", {"password": ["at least one upper case character"]})

def test_validate_password_no_digit_or_punctuation():
    result = validate_password('NoDigitsOrPunctuation')
    assert result == ("error", {"password": ["at least one digit or punctuation character"]})

def test_validate_password_multiple_errors():
    result = validate_password('short')
    assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

def test_validate_password_valid():
    valid_password = 'StrongP@ssw0rd!'
    result = validate_password(valid_password)
    assert result == ("ok", {"password": valid_password})

def test_validate_password_valid_edge_case_min_length():
    valid_password = 'ValidPass1!'
    result = validate_password(valid_password)
    assert result == ("ok", {"password": valid_password})

def test_validate_password_valid_edge_case_max_length():
    valid_password = 'a' * 72
    result = validate_password(valid_password)
    assert result == ("ok", {"password": valid_password})

def test_validate_password_non_string_input():
    result = validate_password(12345)
    assert result == ("error", {"password": ["can't be blank"]})
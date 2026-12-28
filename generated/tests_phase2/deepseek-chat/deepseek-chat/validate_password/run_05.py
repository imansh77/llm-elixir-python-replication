import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_empty_string():
    result = validate_password("")
    assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)", "at least one lower case character", "at least one upper case character", "at least one digit or punctuation character"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)", "at least one upper case character"]})

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

def test_validate_password_no_lowercase():
    result = validate_password("UPPERCASE123!")
    assert result == ("error", {"password": ["at least one lower case character"]})

def test_validate_password_no_uppercase():
    result = validate_password("lowercase123!")
    assert result == ("error", {"password": ["at least one upper case character"]})

def test_validate_password_no_digit_or_punctuation():
    result = validate_password("NoDigitsOrPunct")
    assert result == ("error", {"password": ["at least one digit or punctuation character"]})

def test_validate_password_multiple_errors():
    result = validate_password("weak")
    assert result == ("error", {"password": ["should be at least 12 character(s) and at most 72 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_valid_min_length():
    password = "ValidPass1!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_valid_max_length():
    password = "A" * 72
    result = validate_password(password)
    assert result == ("ok", {"password": password})
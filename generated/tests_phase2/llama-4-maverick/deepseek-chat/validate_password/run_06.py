# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one lower case character", "at least one upper case character"]})

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result == ("error", {"password": ["should be at most 72 character(s)"]})

def test_validate_password_missing_lowercase():
    result = validate_password("ALLCAPS1!")
    assert result == ("error", {"password": ["at least one lower case character"]})

def test_validate_password_missing_uppercase():
    result = validate_password("alllower1!")
    assert result == ("error", {"password": ["at least one upper case character"]})

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("NoDigitsOrPunctuation")
    assert result == ("error", {"password": ["at least one digit or punctuation character"]})

def test_validate_password_multiple_errors():
    result = validate_password("short")
    assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_valid_min_length():
    password = "aA1!" + "a" * 8
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_valid_max_length():
    password = "aA1!" + "a" * 68
    result = validate_password(password)
    assert result == ("ok", {"password": password})
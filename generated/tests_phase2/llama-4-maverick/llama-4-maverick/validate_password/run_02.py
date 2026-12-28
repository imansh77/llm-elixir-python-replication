# test_implementation.py
from implementation import validate_password
import pytest

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_not_string():
    result = validate_password(123)
    assert result == ("error", {"password": ["must be a string"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result[0] == "error"
    assert "should be at least 12 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result[0] == "error"
    assert "should be at most 72 character(s)" in result[1]["password"]

def test_validate_password_missing_lowercase():
    result = validate_password("STRONG1!")
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_missing_uppercase():
    result = validate_password("weak1!")
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("WeakPassword")
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_multiple_errors():
    result = validate_password("weak")
    assert result[0] == "error"
    errors = result[1]["password"]
    assert "should be at least 12 character(s)" in errors
    assert "at least one upper case character" in errors
    assert "at least one digit or punctuation character" in errors

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_valid():
    password = "a" * 12
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]
    assert "at least one digit or punctuation character" in result[1]["password"]

    password = "aA" * 6
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

    password = "aA1" * 4
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_edge_cases():
    # Test with password of length 12
    password = "Aa1!" + "a" * 8
    result = validate_password(password)
    assert result == ("ok", {"password": password})

    # Test with password of length 72
    password = "Aa1!" + "a" * 68
    result = validate_password(password)
    assert result == ("ok", {"password": password})
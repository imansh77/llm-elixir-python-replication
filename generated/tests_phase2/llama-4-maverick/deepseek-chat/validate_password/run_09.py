# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    password = "Short1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at least 12 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    password = "a" * 73
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at most 72 character(s)" in result[1]["password"]

def test_validate_password_missing_lowercase():
    password = "STRONGP@SSW0RD!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_missing_uppercase():
    password = "strongp@ssw0rd!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_missing_digit_or_punctuation():
    password = "StrongPassword"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_multiple_errors():
    password = "weak"
    result = validate_password(password)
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
    # Test password with exactly 12 characters
    password = "Aa1!" + "a" * 8
    result = validate_password(password)
    assert result == ("ok", {"password": password})

    # Test password with exactly 72 characters
    password = "Aa1!" + "a" * 68
    result = validate_password(password)
    assert result == ("ok", {"password": password})
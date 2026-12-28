# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_not_string():
    result = validate_password(123)
    assert result == ("error", {"password": ["must be a string"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result == ("error", {"password": ["should be at least 12 character(s)"]})

def test_validate_password_too_long():
    password = "a" * 73
    result = validate_password(password)
    assert result == ("error", {"password": ["should be at most 72 character(s)"]})

def test_validate_password_missing_lowercase():
    result = validate_password("STRONG1!")
    assert result == ("error", {"password": ["at least one lower case character"]})

def test_validate_password_missing_uppercase():
    result = validate_password("weak1!")
    assert result == ("error", {"password": ["at least one upper case character"]})

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("WeakPassword")
    assert result == ("error", {"password": ["at least one digit or punctuation character"]})

def test_validate_password_multiple_errors():
    result = validate_password("weak")
    expected_errors = [
        "should be at least 12 character(s)",
        "at least one upper case character",
        "at least one digit or punctuation character"
    ]
    assert result == ("error", {"password": expected_errors})

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

@pytest.mark.parametrize("valid_password", [
    "StrongP@ssw0rd!",
    "AnotherStrongP@ssw0rd!",
    "P@ssw0rd!Strong",
])
def test_validate_password_valid_multiple(valid_password):
    result = validate_password(valid_password)
    assert result == ("ok", {"password": valid_password})
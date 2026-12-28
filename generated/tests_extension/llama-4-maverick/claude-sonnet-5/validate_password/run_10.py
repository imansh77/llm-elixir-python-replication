# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_not_string():
    result = validate_password(123)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_empty_string():
    result = validate_password("")
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result[0] == "error"
    assert "should be at least 12 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result[0] == "error"
    assert "should be at least 12 character(s)" in result[1]["password"]

def test_validate_password_missing_lowercase():
    result = validate_password("STRONGP@SSW0RD!")
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_missing_uppercase():
    result = validate_password("strongp@ssw0rd!")
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("StrongPassword")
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

@pytest.mark.parametrize("valid_password", [
    "StrongP@ssw0rd!",
    "P@ssw0rdStrong!",
    "AnotherStrongP@ssw0rd!",
])
def test_validate_password_valid_examples(valid_password):
    result = validate_password(valid_password)
    assert result == ("ok", {"password": valid_password})
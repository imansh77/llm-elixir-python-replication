# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_empty_string():
    result = validate_password("")
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_non_string():
    result = validate_password(123)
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

class TestValidatePasswordEdgeCases:
    def test_min_length(self):
        password = "aA1!" + "a" * 8
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_max_length(self):
        password = "aA1!" + "a" * 68
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_punctuation_characters(self):
        for char in ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"]:
            password = "StrongP" + char + "ssw0rd"
            result = validate_password(password)
            assert result == ("ok", {"password": password})

    def test_digit_characters(self):
        for digit in "0123456789":
            password = "StrongP@ssw" + digit + "rd"
            result = validate_password(password)
            assert result == ("ok", {"password": password})
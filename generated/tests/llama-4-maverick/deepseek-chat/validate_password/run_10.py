# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result[0] == "error"
    assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result[0] == "error"
    assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

def test_validate_password_no_lowercase():
    result = validate_password("ALLCAPS1!")
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_no_uppercase():
    result = validate_password("alllower1!")
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_no_digit_or_punctuation():
    result = validate_password("NoDigitOrPunctuation")
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_multiple_errors():
    result = validate_password("short")
    assert result[0] == "error"
    errors = result[1]["password"]
    assert "should be at least 12 character(s) and at most 72 character(s)" in errors
    assert "at least one upper case character" in errors
    assert "at least one digit or punctuation character" in errors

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

class TestValidatePasswordEdgeCases:
    @pytest.mark.parametrize("password", ["", "a" * 11, "a" * 73])
    def test_validate_password_length_edge_cases(self, password):
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    @pytest.mark.parametrize("password", ["lowercaseonly", "UPPERCASEONLY", "NoDigitsOrPunctuation"])
    def test_validate_password_character_type_edge_cases(self, password):
        result = validate_password(password)
        assert result[0] == "error"
        assert len(result[1]["password"]) > 0
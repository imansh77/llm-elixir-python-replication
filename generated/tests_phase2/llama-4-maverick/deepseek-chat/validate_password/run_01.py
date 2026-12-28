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
    result = validate_password("short")
    expected_errors = ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    expected_errors = ["should be at most 72 character(s)"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_missing_lowercase():
    result = validate_password("ALLCAPS1!")
    expected_errors = ["at least one lower case character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_missing_uppercase():
    result = validate_password("alllower1!")
    expected_errors = ["at least one upper case character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("NoDigitOrPunct")
    expected_errors = ["at least one digit or punctuation character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_multiple_errors():
    result = validate_password("short")
    expected_errors = ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]
    assert result[0] == "error"
    assert result[1]["password"] == expected_errors

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_edge_cases():
    min_length_password = "aA1" + "a" * 9
    max_length_password = "aA1" + "a" * 68
    assert validate_password(min_length_password)[0] == "ok"
    assert validate_password(max_length_password)[0] == "ok"

class TestValidatePasswordCharacterRequirements:
    @pytest.mark.parametrize("password", ["P@ssw0rd!", "Strong1!", "ValidP@ss"])
    def test_validate_password_valid_character_requirements(self, password):
        result = validate_password(password)
        assert result[0] == "ok"

    @pytest.mark.parametrize("password, expected_error", [
        ("alllowercase", ["at least one upper case character", "at least one digit or punctuation character"]),
        ("ALLUPPERCASE", ["at least one lower case character", "at least one digit or punctuation character"]),
        ("123456789012", ["at least one lower case character", "at least one upper case character"]),
    ])
    def test_validate_password_invalid_character_requirements(self, password, expected_error):
        result = validate_password(password)
        assert result[0] == "error"
        assert result[1]["password"] == expected_error
# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_not_string():
    result = validate_password(123)
    assert result == ("error", {"password": ["must be a string"]})

def test_validate_password_too_short():
    result = validate_password("short")
    assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result == ("error", {"password": ["should be at most 72 character(s)"]})

def test_validate_password_missing_lowercase():
    result = validate_password("ALLCAPS123!")
    assert result == ("error", {"password": ["at least one lower case character"]})

def test_validate_password_missing_uppercase():
    result = validate_password("alllower123!")
    assert result == ("error", {"password": ["at least one upper case character"]})

def test_validate_password_missing_digit_punctuation():
    result = validate_password("NoDigitsOrPunct")
    assert result == ("error", {"password": ["at least one digit or punctuation character"]})

def test_validate_password_multiple_errors():
    result = validate_password("short")
    assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_edge_cases():
    min_length_password = "aA1" * 4
    max_length_password = "aA1" * 24
    result_min = validate_password(min_length_password)
    result_max = validate_password(max_length_password)
    assert result_min[0] == "ok"
    assert result_max[0] == "ok"

class TestValidatePasswordEdgeCases:
    def test_empty_string(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one upper case character", "at least one digit or punctuation character"]})

    def test_whitespace(self):
        result = validate_password("   ")
        assert result == ("error", {"password": ["should be at least 12 character(s)", "at least one lower case character", "at least one upper case character", "at least one digit or punctuation character"]})

@pytest.mark.parametrize("password", ["StrongP@ssw0rd!", "AnotherValidP@ssw0rd!"])
def test_validate_password_valid_cases(password):
    result = validate_password(password)
    assert result == ("ok", {"password": password})
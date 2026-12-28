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
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result == ("error", {"password": ["should be at most 72 character(s)"]})

def test_validate_password_missing_lowercase():
    result = validate_password("STRONGP@SSW0RD!")
    assert result == ("error", {"password": ["at least one lower case character"]})

def test_validate_password_missing_uppercase():
    result = validate_password("strongp@ssw0rd!")
    assert result == ("error", {"password": ["at least one upper case character"]})

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("StrongPassword")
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

class TestValidatePasswordEdgeCases:
    @pytest.mark.parametrize("password", ["", "a" * 11])
    def test_validate_password_length_edge_cases(self, password):
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    @pytest.mark.parametrize("password", ["a" * 72, "a" * 73])
    def test_validate_password_max_length_edge_cases(self, password):
        result = validate_password(password)
        if len(password) > 72:
            assert result == ("error", {"password": ["should be at most 72 character(s)"]})
        else:
            assert result[0] == "ok"

def test_validate_password_regex_edge_cases():
    # Test passwords with different character types
    passwords = [
        ("lowercaseonly", ["at least one upper case character", "at least one digit or punctuation character"]),
        ("UPPERCASEONLY", ["at least one lower case character", "at least one digit or punctuation character"]),
        ("123456789012", ["at least one lower case character", "at least one upper case character"]),
        ("P@ssw0rd!", []),
    ]
    for password, expected_errors in passwords:
        result = validate_password(password)
        if expected_errors:
            assert result == ("error", {"password": expected_errors})
        else:
            assert result[0] == "ok"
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

def test_validate_password_length_edge_cases():
    min_length_password = "aA1" + "a" * 9
    max_length_password = "aA1" + "a" * 69
    result_min = validate_password(min_length_password)
    result_max = validate_password(max_length_password)
    assert result_min == ("ok", {"password": min_length_password})
    assert result_max == ("ok", {"password": max_length_password})

class TestValidatePasswordComplexity:
    @pytest.mark.parametrize("password", [
        "StrongP@ssw0rd!",
        "P@ssw0rd!Strong",
        "1!StrongP@ssw0rd"
    ])
    def test_validate_password_complexity(self, password):
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize("password, missing", [
        ("strongp@ssw0rd!", "at least one upper case character"),
        ("STRONGP@SSW0RD!", "at least one lower case character"),
        ("StrongPassword", "at least one digit or punctuation character"),
    ])
    def test_validate_password_missing_character_type(self, password, missing):
        result = validate_password(password)
        assert result[0] == "error"
        assert missing in result[1]["password"]
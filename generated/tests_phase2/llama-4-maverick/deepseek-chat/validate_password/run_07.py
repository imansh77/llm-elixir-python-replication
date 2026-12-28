# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    password = "Short1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at least 12 character(s) and at most 72" in result[1]["password"]

def test_validate_password_too_long():
    password = "a" * 73 + "1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at least 12 character(s) and at most 72" in result[1]["password"]

def test_validate_password_no_lowercase():
    password = "STRONGP@SSW0RD!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_no_uppercase():
    password = "weakp@ssw0rd!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_no_digit_or_punctuation():
    password = "WeakPassword"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_multiple_errors():
    password = "weak"
    result = validate_password(password)
    assert result[0] == "error"
    errors = result[1]["password"]
    assert "should be at least 12 character(s) and at most 72" in errors
    assert "at least one upper case character" in errors
    assert "at least one digit or punctuation character" in errors

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_valid():
    password = "a" * 12
    password += "1!"
    password += "A"
    result = validate_password(password)
    assert result[0] == "ok"

def test_validate_password_length_max_valid():
    password = "a" * 72
    password += "1!"
    password += "A"
    result = validate_password(password)
    assert result[0] == "ok"

class TestValidatePasswordEdgeCases:
    @pytest.mark.parametrize("password", ["", "a" * 11, "a" * 73])
    def test_validate_password_length_edge_cases(self, password):
        result = validate_password(password)
        assert result[0] == "error"

    @pytest.mark.parametrize("password", [None, ""])
    def test_validate_password_missing_or_empty(self, password):
        result = validate_password(password)
        assert result[0] == "error"
        if password is None:
            assert "can't be blank" in result[1]["password"]
        else:
            assert "should be at least 12 character(s) and at most 72" in result[1]["password"]

def test_validate_password_complexity_valid():
    passwords = [
        "StrongP@ssw0rd!",
        "P@ssw0rd!Strong",
        "1!StrongP@ssw0rd"
    ]
    for password in passwords:
        result = validate_password(password)
        assert result == ("ok", {"password": password})
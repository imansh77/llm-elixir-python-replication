# test_implementation.py
from implementation import validate_password
import pytest

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    password = "Short1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be between 12 and 72 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    password = "a" * 73 + "1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be between 12 and 72 character(s)" in result[1]["password"]

def test_validate_password_no_lowercase():
    password = "STRONGPASSWORD1!"
    result = validate_password(password)
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_no_uppercase():
    password = "weakpassword1!"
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
    assert "should be between 12 and 72 character(s)" in errors
    assert "at least one upper case character" in errors
    assert "at least one digit or punctuation character" in errors

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_valid():
    password = "a" * 12 + "1!"
    result = validate_password(password)
    assert result[0] == "ok"
    password = "a" * 72 + "1!"
    result = validate_password(password)
    assert result[0] == "ok"

def test_validate_password_complexity_valid():
    passwords = [
        "StrongP@ssw0rd!",
        "P@ssw0rd!Strong",
        "1!StrongPassword",
    ]
    for password in passwords:
        result = validate_password(password)
        assert result == ("ok", {"password": password})

class TestValidatePasswordEdgeCases:
    @pytest.mark.parametrize("password", ["a" * 12, "a" * 12 + "1"])
    def test_validate_password_lowercase_only(self, password):
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    @pytest.mark.parametrize("password", ["A" * 12 + "1!", "A" * 13 + "1!"])
    def test_validate_password_uppercase_only(self, password):
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    @pytest.mark.parametrize("password", ["1!" + "a" * 10, "1!" + "A" * 10])
    def test_validate_password_digit_punctuation_only(self, password):
        result = validate_password(password)
        assert result[0] == "error"
        if password.islower():
            assert "at least one upper case character" in result[1]["password"]
        else:
            assert "at least one lower case character" in result[1]["password"]
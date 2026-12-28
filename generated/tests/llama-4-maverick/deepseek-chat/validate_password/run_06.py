# test_implementation.py
import pytest
from implementation import validate_password

def test_validate_password_none():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result[0] == "error"
    assert "should be at least 12 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result[0] == "error"
    assert "should be at most 72 character(s)" in result[1]["password"]

def test_validate_password_missing_lowercase():
    result = validate_password("STRONGPASSWORD1!")
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_missing_uppercase():
    result = validate_password("weakpassword1!")
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("WeakPassword")
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_multiple_errors():
    result = validate_password("weak")
    assert result[0] == "error"
    errors = result[1]["password"]
    assert "should be at least 12 character(s)" in errors
    assert "at least one upper case character" in errors
    assert "at least one digit or punctuation character" in errors

def test_validate_password_exact_length():
    password = "a" * 12
    result = validate_password(password + "A1!")
    assert result[0] == "ok"
    result = validate_password(password + "A1")
    assert result[0] == "ok"

def test_validate_password_max_length():
    password = "a" * 72
    result = validate_password(password + "A1!")
    assert result[0] == "ok"

class TestValidatePasswordEdgeCases:
    @pytest.mark.parametrize("password", ["", " "])
    def test_validate_password_empty_or_whitespace(self, password):
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    @pytest.mark.parametrize("password", ["P@ssw0rd", "P@ssw0rdP@ssw0rdP@ssw0rdP@ssw0rdP@ssw0rdP@ssw0rdP@ssw0rdP@"])
    def test_validate_password_length_edge_cases(self, password):
        result = validate_password(password)
        if len(password) < 12:
            assert "should be at least 12 character(s)" in result[1]["password"]
        elif len(password) > 72:
            assert "should be at most 72 character(s)" in result[1]["password"]
        else:
            assert result[0] == "ok" or "password" in result[1]
# test_implementation.py
from implementation import validate_password

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    result = validate_password("Short1!")
    assert result[0] == "error"
    assert "should be between 12 and 72 character(s)" in result[1]["password"]

def test_validate_password_too_long():
    long_password = "a" * 73
    result = validate_password(long_password)
    assert result[0] == "error"
    assert "should be between 12 and 72 character(s)" in result[1]["password"]

def test_validate_password_no_lowercase():
    result = validate_password("NOLOWERCASE1!")
    assert result[0] == "error"
    assert "at least one lower case character" in result[1]["password"]

def test_validate_password_no_uppercase():
    result = validate_password("nouppercase1!")
    assert result[0] == "error"
    assert "at least one upper case character" in result[1]["password"]

def test_validate_password_no_digit_or_punctuation():
    result = validate_password("NoDigitOrPunctuation")
    assert result[0] == "error"
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_multiple_errors():
    result = validate_password("weak")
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
    password = "a" * 12
    result = validate_password(password)
    assert result[0] == "ok"

def test_validate_password_length_max_valid():
    password = "a" * 72
    result = validate_password(password)
    assert result[0] == "ok"

class TestValidatePasswordEdgeCases:
    def test_empty_string(self):
        result = validate_password("")
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" not in errors  # because it's an empty string, not because it lacks lowercase
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_whitespace_password(self):
        password = " " * 12
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
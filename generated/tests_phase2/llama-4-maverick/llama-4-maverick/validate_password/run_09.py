# test_implementation.py
from implementation import validate_password

def test_validate_password_missing():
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
    result = validate_password("ALLCAPS1!")
    assert "at least one lower case character" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_missing_uppercase():
    result = validate_password("alllower1!")
    assert "at least one upper case character" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_missing_digit_or_punctuation():
    result = validate_password("NoDigitOrPunct")
    assert "at least one digit or punctuation character" in result[1]["password"]
    assert result[0] == "error"

def test_validate_password_multiple_errors():
    result = validate_password("short")
    errors = result[1]["password"]
    assert "should be at least 12 character(s)" in errors
    assert "at least one upper case character" in errors
    assert "at least one digit or punctuation character" in errors
    assert result[0] == "error"

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

class TestValidatePasswordEdgeCases:
    def test_empty_string(self):
        result = validate_password("")
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert result[0] == "error"

    def test_min_length(self):
        password = "aA1!" + "a" * 8
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_max_length(self):
        password = "aA1!" + "a" * 68
        result = validate_password(password)
        assert result == ("ok", {"password": password})
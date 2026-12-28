# test_implementation.py
from implementation import validate_password

def test_validate_password_missing():
    result = validate_password(None)
    assert result == ("error", {"password": ["can't be blank"]})

def test_validate_password_too_short():
    password = "Short1!"
    result = validate_password(password)
    assert result == ("error", {"password": ["should be at least 12 character(s)"]})

def test_validate_password_too_long():
    password = "a" * 73
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at least 12 character(s)" not in result[1]["password"]
    assert "at least one lower case character" in result[1]["password"]
    assert "at least one upper case character" not in result[1]["password"]
    assert "at least one digit or punctuation character" not in result[1]["password"]

def test_validate_password_no_lowercase():
    password = "STRONGP@SSW0RD!"
    result = validate_password(password)
    assert result == ("error", {"password": ["at least one lower case character"]})

def test_validate_password_no_uppercase():
    password = "weakp@ssw0rd!"
    result = validate_password(password)
    assert result == ("error", {"password": ["at least one upper case character"]})

def test_validate_password_no_digit_or_punctuation():
    password = "WeakPassword"
    result = validate_password(password)
    assert result == ("error", {"password": ["at least one digit or punctuation character"]})

def test_validate_password_multiple_errors():
    password = "weak"
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at least 12 character(s)" in result[1]["password"]
    assert "at least one upper case character" in result[1]["password"]
    assert "at least one digit or punctuation character" in result[1]["password"]

def test_validate_password_valid():
    password = "StrongP@ssw0rd!"
    result = validate_password(password)
    assert result == ("ok", {"password": password})

def test_validate_password_length_valid():
    password = "a" * 12
    result = validate_password(password)
    assert result[0] == "error"
    assert "should be at least 12 character(s)" not in result[1]["password"]

def test_validate_password_length_max_valid():
    password = "aA1!" + "a" * 68
    result = validate_password(password)
    assert result[0] == "ok"
    assert result == ("ok", {"password": password})

class TestValidatePasswordEdgeCases:
    def test_empty_string(self):
        result = validate_password("")
        assert result[0] == "error"
        assert "can't be blank" not in result[1]["password"]
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_whitespace(self):
        password = " " * 12
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one digit or punctuation character" in result[1]["password"]
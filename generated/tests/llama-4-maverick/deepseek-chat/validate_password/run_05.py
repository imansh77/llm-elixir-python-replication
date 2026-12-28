# test_implementation.py
from implementation import validate_password
import pytest

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        result = validate_password(12345)
        assert result == ("error", {"password": ["must be a string"]})

    def test_too_short_password(self):
        result = validate_password("Short1!")
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    def test_too_long_password(self):
        long_password = "a" * 73
        result = validate_password(long_password)
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    def test_missing_lowercase(self):
        result = validate_password("ALLCAPS1!")
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_missing_uppercase(self):
        result = validate_password("alllower1!")
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_missing_digit_or_punctuation(self):
        result = validate_password("NoDigitsOrPunctuation")
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_multiple_errors(self):
        result = validate_password("weak")
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_valid_password(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_length_edge_cases(self):
        # Test minimum length
        min_length_password = "aA1!" + "a" * 8
        result = validate_password(min_length_password)
        assert result == ("ok", {"password": min_length_password})
        
        # Test maximum length
        max_length_password = "aA1!" + "a" * 68
        result = validate_password(max_length_password)
        assert result == ("ok", {"password": max_length_password})

    def test_password_with_punctuation(self):
        password = "P@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit(self):
        password = "Password123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})
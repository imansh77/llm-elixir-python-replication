import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_valid_password(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        password = "Short1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_long_password(self):
        password = "a" * 73
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    def test_no_lowercase(self):
        password = "NOLOWERCASE1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_no_uppercase(self):
        password = "nouppercase1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_no_digit_or_punctuation(self):
        password = "NoDigitOrPunct"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        password = "weak"
        result = validate_password(password)
        assert result == ("error", {"password": [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character"
        ]})

    def test_edge_case_min_length(self):
        password = "Exactly12!!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_edge_case_max_length(self):
        password = "a" * 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})
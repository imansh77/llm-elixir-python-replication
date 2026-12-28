import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_short_password(self):
        result = validate_password("short")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})

    def test_long_password(self):
        result = validate_password("A" * 73)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_weak_password_no_uppercase(self):
        result = validate_password("weakpassword1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_weak_password_no_digit(self):
        result = validate_password("WeakPassword!")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_weak_password_no_punctuation(self):
        result = validate_password("WeakPassword1")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_valid_password(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_valid_password_with_special_characters(self):
        result = validate_password("ValidP@ssw0rd123!")
        assert result == ("ok", {"password": "ValidP@ssw0rd123!"})

    def test_multiple_errors(self):
        result = validate_password("weak")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})
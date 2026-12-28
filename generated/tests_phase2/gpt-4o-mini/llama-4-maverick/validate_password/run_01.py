import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_short_password(self):
        result = validate_password("short")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})

    def test_long_password(self):
        result = validate_password("A" * 73)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_missing_lowercase(self):
        result = validate_password("NOLOWERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        result = validate_password("nouppercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        result = validate_password("NoDigitOrPunctuation")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_weak_password(self):
        result = validate_password("weakpassword")
        assert result == ("error", {"password": ["at least one upper case character", 
                                                  "at least one digit or punctuation character"]})

    def test_strong_password(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_password_with_all_requirements(self):
        result = validate_password("Valid1Password!")
        assert result == ("ok", {"password": "Valid1Password!"})

    def test_password_with_exact_length(self):
        result = validate_password("A1" + "a" * 10 + "!")
        assert result == ("ok", {"password": "A1" + "a" * 10 + "!"})

    def test_password_with_minimum_length(self):
        result = validate_password("A1" + "a" * 10 + "!")
        assert result == ("ok", {"password": "A1" + "a" * 10 + "!"})

    def test_password_with_maximum_length(self):
        result = validate_password("A1" + "a" * 70 + "!")
        assert result == ("ok", {"password": "A1" + "a" * 70 + "!"})
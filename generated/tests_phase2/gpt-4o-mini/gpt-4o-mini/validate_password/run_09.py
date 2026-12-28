import pytest
from implementation import validate_password

class TestValidatePassword:

    def test_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one lower case character", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one lower case character", 
                                                  "at least one upper case character"]})

    def test_long_password(self):
        result = validate_password("A" * 73)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one lower case character", 
                                                  "at least one digit or punctuation character"]})

    def test_no_lowercase(self):
        result = validate_password("ALLUPPERCASE1!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_no_uppercase(self):
        result = validate_password("alllowercase1!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_no_digit_or_punctuation(self):
        result = validate_password("NoDigitsOrPunctuation")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_valid_password(self):
        result = validate_password("Valid1Password!")
        assert result == ("ok", {"password": "Valid1Password!"})

    def test_multiple_errors(self):
        result = validate_password("short")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)", 
                                                  "at least one upper case character", 
                                                  "at least one digit or punctuation character"]})
import pytest
from implementation import validate_password

class TestValidatePassword:
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password(self):
        result = validate_password(12345)
        assert result == ("error", {"password": ["must be a string"]})

    def test_short_password(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_long_password(self):
        long_pw = "A" * 73 + "a1!"
        result = validate_password(long_pw)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_missing_lowercase(self):
        result = validate_password("UPPERCASE123!")
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_uppercase(self):
        result = validate_password("lowercase123!")
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_digit_or_punctuation(self):
        result = validate_password("MissingSpecialChars")
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_multiple_errors(self):
        result = validate_password("short")
        assert result == (
            "error",
            {
                "password": [
                    "should be between 12 and 72 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )

    def test_valid_password(self):
        valid_pw = "ValidPassword123!"
        result = validate_password(valid_pw)
        assert result == ("ok", {"password": valid_pw})

    def test_min_length_password(self):
        min_len_pw = "MinLenPass1!"
        result = validate_password(min_len_pw)
        assert result == ("ok", {"password": min_len_pw})

    def test_max_length_password(self):
        max_len_pw = "A" * 72
        result = validate_password(max_len_pw)
        assert result == ("ok", {"password": max_len_pw})

    def test_all_character_types(self):
        all_chars_pw = "Aa1!Bb2@Cc3#"
        result = validate_password(all_chars_pw)
        assert result == ("ok", {"password": all_chars_pw})
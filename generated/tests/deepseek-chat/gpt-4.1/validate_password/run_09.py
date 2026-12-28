import pytest
from implementation import validate_password


class TestValidatePassword:
    # Test empty/missing passwords
    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_whitespace_only_password(self):
        result = validate_password("   ")
        assert result == ("error", {"password": ["can't be blank"]})

    # Test length constraints
    def test_password_too_short(self):
        result = validate_password("Short1!")
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_password_too_long(self):
        long_pw = "A" * 73 + "a1!"
        result = validate_password(long_pw)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    def test_password_min_length(self):
        pw = "Exactly12ch!"
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_max_length(self):
        pw = "A" * 69 + "a1!"  # 72 chars total
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    # Test character type requirements
    def test_no_lowercase(self):
        pw = "UPPERCASE123!"
        result = validate_password(pw)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_no_uppercase(self):
        pw = "lowercase123!"
        result = validate_password(pw)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_no_digit_or_punctuation(self):
        pw = "NoDigitsOrPunct"
        result = validate_password(pw)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    # Test multiple errors
    def test_multiple_errors(self):
        pw = "short"
        result = validate_password(pw)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )

    # Test valid passwords
    def test_valid_password_all_requirements(self):
        pw = "ValidPassw0rd!"
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_valid_password_with_punctuation(self):
        pw = "Another@Valid1"
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_valid_password_with_all_chars(self):
        pw = "ABCdef123!@#"
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})
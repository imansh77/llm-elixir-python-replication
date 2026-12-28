# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    # --- Fixtures ---
    @pytest.fixture
    def valid_password(self):
        return "ValidP@ssw0rd1"

    # --- Success cases ---
    def test_valid_password_returns_ok(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_password_with_all_required_characters(self):
        password = "A1b!cdefghij"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_72_characters(self):
        password = "A1b" + "x" * 69  # 3 + 69 = 72
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and None cases ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Length validation ---
    def test_password_too_short(self):
        password = "A1b!cdefg"  # 10 chars
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_password_too_long(self):
        password = "A1b" + "x" * 70  # 3 + 70 = 73
        assert len(password) == 73
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    # --- Character class validation ---
    def test_missing_uppercase(self):
        password = "validp@ssw0rd1"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_missing_lowercase(self):
        password = "VALIDP@SSW0RD1"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_missing_digit_and_punctuation(self):
        password = "ValidPassword"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    def test_missing_digit_but_has_punctuation(self):
        password = "ValidPassword!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_missing_punctuation_but_has_digit(self):
        password = "ValidPassword1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Multiple errors ---
    def test_multiple_errors_all_missing(self):
        password = "short"
        result = validate_password(password)
        # Only length error is reported due to 'elif' in implementation
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    def test_multiple_character_class_errors(self):
        password = "weakpassword"  # no uppercase, no digit/punctuation, >=12 chars
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_all_character_class_errors(self):
        password = "abcdefghijkz"  # 12 chars, all lowercase, no uppercase, no digit/punct
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    # --- Type validation ---
    def test_non_string_password_type(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["must be a string"]})

    def test_password_is_empty_string(self):
        result = validate_password("")
        # Empty string is <12 chars, so only length error
        assert result == ("error", {"password": ["should be at least 12 character(s)"]})

    # --- Edge: exactly 12 and 72 chars with all requirements ---
    def test_password_exactly_12_chars_valid(self):
        password = "A1b!cdefghij"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_chars_valid(self):
        password = "A1b" + "x" * 69  # 3 + 69 = 72
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: 73 chars (too long) ---
    def test_password_just_over_72_chars(self):
        password = "A1b" + "x" * 70  # 3 + 70 = 73
        assert len(password) == 73
        result = validate_password(password)
        assert result == ("error", {"password": ["should be at most 72 character(s)"]})

    # --- Edge: password with only required classes, minimum length ---
    def test_password_minimum_length_and_classes(self):
        password = "A1bcdefghijk"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})
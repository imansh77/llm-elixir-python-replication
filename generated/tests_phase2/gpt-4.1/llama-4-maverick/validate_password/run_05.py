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

    def test_password_with_all_required_characters_and_length_12(self):
        password = "A1b!c2d3e4f5"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_required_characters_and_length_72(self):
        # 72 chars: 1 upper, 1 lower, 1 digit, rest 'a'
        password = "A" + "a" * 69 + "1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and missing cases ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Length validation ---
    def test_password_too_short_returns_length_error(self):
        password = "A1b!c2d3"  # 9 chars
        result = validate_password(password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_password_too_long_returns_length_error(self):
        password = "A" + "a" * 71 + "1"  # 73 chars
        result = validate_password(password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    # --- Character class validation ---
    def test_password_missing_lowercase(self):
        password = "PASSWORD123!"
        # 13 chars, no lowercase
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_password_missing_uppercase(self):
        password = "password123!"
        # 13 chars, no uppercase
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_password_missing_digit_and_punctuation(self):
        password = "PasswordOnly"
        # 12 chars, has upper/lower, no digit/punctuation
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    # --- Multiple errors ---
    def test_password_multiple_errors(self):
        password = "short"
        # 5 chars, no upper, no digit/punct, has lower
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be between 12 and 72 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_missing_all_character_types(self):
        password = "aaaaaaaaaaaa"  # 12 chars, all lowercase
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

    def test_password_missing_upper_and_digit(self):
        password = "lowercaseonly!"
        # 15 chars, has lower, has punctuation, no upper
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character"
                ]
            }
        )

    def test_password_missing_lower_and_digit(self):
        password = "UPPERCASEONLY!"
        # 15 chars, has upper, has punctuation, no lower
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one lower case character"
                ]
            }
        )

    def test_password_missing_lower_and_upper(self):
        password = "123456789012"
        # 12 chars, all digits
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one lower case character",
                    "at least one upper case character"
                ]
            }
        )

    # --- Edge: exactly 12 and 72 chars with all requirements ---
    def test_password_exactly_12_chars_valid(self):
        password = "A1b2c3d4e5f6"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_chars_valid(self):
        # 1 upper, 1 lower, 1 digit, 69 'a'
        password = "A" + "a" * 69 + "1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: exactly 11 and 73 chars (invalid) ---
    def test_password_exactly_11_chars_invalid(self):
        password = "A1b2c3d4e5f"
        result = validate_password(password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_password_exactly_73_chars_invalid(self):
        password = "A" + "a" * 71 + "1"
        result = validate_password(password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    # --- Edge: punctuation as only digit/punct requirement ---
    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_password_with_each_punctuation_valid(self, punct):
        password = f"Aa{punct}abcdefghij"
        # 14 chars, has upper, lower, and one punctuation
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: digit as only digit/punct requirement ---
    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_password_with_each_digit_valid(self, digit):
        password = f"Aa{digit}abcdefghij"
        # 14 chars, has upper, lower, and one digit
        result = validate_password(password)
        assert result == ("ok", {"password": password})
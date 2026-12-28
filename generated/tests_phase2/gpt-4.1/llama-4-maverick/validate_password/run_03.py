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

    def test_password_with_all_required_characters_and_length(self):
        password = "A1b!c2d@e3f#"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_just_minimum_length(self):
        password = "A1b2c3d4e5f6"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_maximum_length(self):
        password = "A" + "b" * 70 + "1"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: Blank/None ---
    def test_password_none_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: Length ---
    def test_password_too_short(self):
        password = "A1b2c3d4e5"  # 11 chars
        result = validate_password(password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    def test_password_too_long(self):
        password = "A" + "b" * 71 + "1"  # 73 chars
        assert len(password) == 73
        result = validate_password(password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    # --- Error: Missing character types ---
    def test_password_missing_uppercase(self):
        password = "validpassword1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    def test_password_missing_lowercase(self):
        password = "VALIDPASSWORD1!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    def test_password_missing_digit_and_punctuation(self):
        password = "ValidPassword"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    # --- Error: Multiple validation failures ---
    def test_password_multiple_errors(self):
        password = "weakpassword"
        result = validate_password(password)
        # Should be missing uppercase and digit/punctuation
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_too_short_and_missing_types(self):
        password = "short"
        result = validate_password(password)
        # Too short, missing uppercase, missing digit/punctuation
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

    def test_password_none_and_other_errors_only_returns_blank(self):
        # None should only return "can't be blank", not other errors
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Edge: Only required types, minimum length ---
    def test_password_with_only_required_types_and_min_length(self):
        password = "A1bcdefghijk"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: All required types, maximum length ---
    def test_password_with_all_types_and_max_length(self):
        password = "A" + "b" * 69 + "1"
        assert len(password) == 71
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: All required types, just over max length ---
    def test_password_with_all_types_and_over_max_length(self):
        password = "A" + "b" * 70 + "1!"
        assert len(password) == 73
        result = validate_password(password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    # --- Edge: All required types, just under min length ---
    def test_password_with_all_types_and_under_min_length(self):
        password = "A1bcdefghij"
        assert len(password) == 11
        result = validate_password(password)
        assert result == ("error", {"password": ["should be between 12 and 72 character(s)"]})

    # --- Edge: Only punctuation as digit/punctuation ---
    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_password_with_punctuation_as_digit_or_punct(self, punct):
        password = f"Aa{punct}bcdefghij"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: Only digit as digit/punctuation ---
    def test_password_with_digit_as_digit_or_punct(self):
        password = "Aa1bcdefghij"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: All errors at once ---
    def test_password_empty_string(self):
        password = ""
        result = validate_password(password)
        # Empty string is not None, so all checks apply
        assert result == (
            "error",
            {
                "password": [
                    "should be between 12 and 72 character(s)",
                    "at least one lower case character",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )
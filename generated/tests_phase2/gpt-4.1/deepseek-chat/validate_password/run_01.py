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

    def test_password_with_maximum_length(self):
        password = "A1b!" + "x" * 68  # 4 + 68 = 72
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and type errors ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_type_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["must be a string"]})

    # --- Length errors ---
    def test_password_too_short(self):
        password = "A1b!cdefg"  # 9 chars
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

    def test_password_too_long(self):
        password = "A1b!" + "x" * 69  # 4 + 69 = 73
        assert len(password) == 73
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at most 72 character(s)"]}
        )

    # --- Character class errors ---
    def test_missing_lowercase(self):
        password = "A1!A1!A1!A1!"  # 12 chars, no lowercase
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_missing_uppercase(self):
        password = "a1!a1!a1!a1!"  # 12 chars, no uppercase
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_missing_digit_and_punctuation(self):
        password = "Abcdefghijkl"  # 12 chars, no digit or punctuation
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    # --- Multiple errors ---
    def test_multiple_errors_all_missing(self):
        password = "short"  # <12, no upper, no digit/punct
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_multiple_errors_length_and_missing_classes(self):
        password = "abcdefghijk"  # 11 chars, no upper, no digit/punct
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_multiple_errors_length_and_missing_lowercase(self):
        password = "A1!A1!A1!"  # 9 chars, no lowercase
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one lower case character"
                ]
            }
        )

    def test_multiple_errors_too_long_and_missing_uppercase(self):
        password = "a1!a1!a1!a1!" + "x" * 61  # 12 + 61 = 73, no uppercase
        assert len(password) == 73
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be at most 72 character(s)",
                    "at least one upper case character"
                ]
            }
        )

    # --- Edge cases ---
    def test_password_with_only_required_classes_and_min_length(self):
        password = "A1bcdefghijk"  # 12 chars, has upper, lower, digit
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_classes_and_max_length(self):
        password = "A1b!" + "x" * 68  # 72 chars, has all required
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_punctuation_in_class(self):
        # All required classes, using punctuation
        password = "A!bcdefghijk"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit_but_no_punctuation(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_but_no_digit(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Example from spec ---
    def test_spec_example_missing_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_spec_example_weak_password(self):
        result = validate_password("weakpassword")
        assert result == (
            "error",
            {"password": [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]}
        )

    def test_spec_example_strong_password(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})
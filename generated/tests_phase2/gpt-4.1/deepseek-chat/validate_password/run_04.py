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

    def test_valid_password_with_72_characters(self):
        pw = "A1a!" * 18  # 4*18 = 72
        assert len(pw) == 72
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    # --- Required field and type checks ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_type_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["must be a string"]})

    # --- Length constraints ---
    def test_password_too_short_returns_length_error(self):
        pw = "A1a!" * 2  # 8 chars
        assert len(pw) == 8
        result = validate_password(pw)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_too_long_returns_length_error(self):
        pw = "A1a!" * 19  # 76 chars
        assert len(pw) == 76
        result = validate_password(pw)
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    # --- Character class constraints ---
    def test_missing_lowercase_returns_lowercase_error(self):
        pw = "PASSWORD1234!"
        result = validate_password(pw)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_missing_uppercase_returns_uppercase_error(self):
        pw = "password1234!"
        result = validate_password(pw)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_missing_digit_and_punctuation_returns_digit_punct_error(self):
        pw = "PasswordOnly"
        assert len(pw) >= 12
        result = validate_password(pw)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Multiple errors ---
    def test_multiple_errors_all_reported(self):
        pw = "short"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" in errors

    def test_multiple_character_class_errors(self):
        pw = "weakpassword"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "should be at least 12 character(s)" not in errors  # 13 chars

    def test_all_errors_for_empty_string(self):
        pw = ""
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Edge cases ---
    def test_password_with_only_digits_and_punctuations(self):
        pw = "1234567890!@#"
        assert len(pw) >= 12
        result = validate_password(pw)
        errors = result[1]["password"]
        assert result[0] == "error"
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_with_all_required_classes_at_min_length(self):
        pw = "A1a!A1a!A1a!"
        assert len(pw) == 12
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_all_required_classes_at_max_length(self):
        pw = ("A1a!" * 18)  # 72 chars
        assert len(pw) == 72
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_unicode_letters(self):
        pw = "ÁbcdéfGHIJK1!"
        # Contains uppercase, lowercase, digit, punctuation, and is >=12 chars
        result = validate_password(pw)
        # Only ASCII [a-z] and [A-Z] are matched, so Á may not count as uppercase
        # But 'GHIJK' is ASCII uppercase, so should pass
        assert result == ("ok", {"password": pw})

    def test_password_with_only_spaces(self):
        pw = " " * 12
        result = validate_password(pw)
        errors = result[1]["password"]
        assert result[0] == "error"
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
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

    def test_valid_password_with_min_length(self):
        password = "A1b!cdefghij"  # 12 chars, meets all requirements
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_max_length(self):
        password = "A1b!" + "x" * 68  # 4 + 68 = 72 chars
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

    def test_empty_string_password_returns_length_and_complexity_errors(self):
        result = validate_password("")
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Length errors ---
    def test_password_too_short(self):
        password = "A1b!cdefg"  # 10 chars
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    def test_password_too_long(self):
        password = "A1b!" + "x" * 69  # 4 + 69 = 73 chars
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    # --- Complexity errors ---
    def test_password_missing_uppercase(self):
        password = "validp@ssw0rd"  # no uppercase
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors

    def test_password_missing_lowercase(self):
        password = "VALIDP@SSW0RD"  # no lowercase
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors

    def test_password_missing_digit_and_punctuation(self):
        password = "ValidPassword"  # no digit or punctuation
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one digit or punctuation character" in errors

    # --- Multiple errors ---
    def test_password_multiple_complexity_errors(self):
        password = "weakpassword"  # no uppercase, no digit/punctuation
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_multiple_errors_length_and_complexity(self):
        password = "short"  # too short, missing uppercase, missing digit/punct
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_all_complexity_errors(self):
        password = "abcdefghijkz"  # 12 chars, only lowercase
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    # --- Edge cases ---
    def test_password_with_only_required_characters(self):
        password = "A1bcdefghijk"  # 12 chars, has uppercase, lowercase, digit
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_punctuation_for_digit_requirement(self):
        password = "Abcdefghijk!"  # 12 chars, has uppercase, lowercase, punctuation
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_special_characters(self):
        password = "A!b@c#d$e%f^g"  # 13 chars, has uppercase, lowercase, punctuation
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        password = "Abcdefghijk1😊"  # 13 chars, has uppercase, lowercase, digit, emoji
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_just_enough_length_and_all_requirements(self):
        password = "A1b2c3d4e5f6"  # 12 chars, has uppercase, lowercase, digits
        result = validate_password(password)
        assert result == ("ok", {"password": password})
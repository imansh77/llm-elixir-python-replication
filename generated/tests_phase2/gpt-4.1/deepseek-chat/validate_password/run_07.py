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

    def test_valid_password_with_all_required_characters(self):
        password = "aA1!bcdefghij"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_max_length(self):
        password = "A1!" + "a" * 69  # 72 chars
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and None cases ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Length validation ---
    def test_password_too_short(self):
        password = "A1!bcdefg"  # 10 chars
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72" in result[1]["password"]

    def test_password_too_long(self):
        password = "A1!" + "a" * 70  # 73 chars
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72" in result[1]["password"]

    # --- Character class validation ---
    def test_missing_lowercase(self):
        password = "A1!A1!A1!A1!"  # 12 chars, no lowercase
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_missing_uppercase(self):
        password = "a1!a1!a1!a1!"  # 12 chars, no uppercase
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_missing_digit_and_punctuation(self):
        password = "AbcdefghijkL"  # 12 chars, no digit or punctuation
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Multiple errors ---
    def test_multiple_errors_all_missing(self):
        password = "short"  # too short, missing upper, missing digit/punct
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        # Lowercase is present, so not expected

    def test_multiple_errors_missing_upper_and_digit(self):
        password = "weakpassword"  # 13 chars, no uppercase, no digit/punct
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_multiple_errors_too_short_and_missing_classes(self):
        password = "abc"  # too short, missing upper, missing digit/punct
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    # --- Edge cases ---
    def test_password_with_only_required_classes_and_min_length(self):
        password = "A1!abcdefghij"  # 13 chars, has upper, digit, punct, lower
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_classes_and_max_length(self):
        password = "A1!" + "a" * 69  # 72 chars
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_punctuation_and_required_classes(self):
        password = "A" + "a" * 10 + "!"  # 12 chars, has upper, lower, punct
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Output format ---
    def test_error_output_is_dict_with_list(self):
        password = "alllowercasepassword"
        result = validate_password(password)
        assert result[0] == "error"
        assert isinstance(result[1], dict)
        assert isinstance(result[1]["password"], list)
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one digit or punctuation character" in result[1]["password"]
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
        pw = "A" + "b" * 70 + "1"
        # 1 upper, 70 lower, 1 digit = 72 chars
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_valid_password_with_all_required_types(self):
        pw = "aA1" + "b" * 9  # 12 chars, has lower, upper, digit
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    # --- Blank and missing cases ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Length validation ---
    def test_password_too_short(self):
        pw = "Aa1" + "b" * 8  # 11 chars
        result = validate_password(pw)
        assert result == (
            "error",
            {"password": ["should be between 12 and 72 character(s)"]}
        )

    def test_password_too_long(self):
        pw = "A" + "b" * 71 + "1"  # 73 chars
        result = validate_password(pw)
        assert result == (
            "error",
            {"password": ["should be between 12 and 72 character(s)"]}
        )

    # --- Character type validation ---
    def test_missing_lowercase(self):
        pw = "A" * 12 + "1"
        pw = pw[:12]  # 12 chars, all upper, has digit
        result = validate_password(pw)
        assert "at least one lower case character" in result[1]["password"]
        assert result[0] == "error"

    def test_missing_uppercase(self):
        pw = "a" * 12 + "1"
        pw = pw[:12]  # 12 chars, all lower, has digit
        result = validate_password(pw)
        assert "at least one upper case character" in result[1]["password"]
        assert result[0] == "error"

    def test_missing_digit_and_punctuation(self):
        pw = "AbcdefghijkL"  # 12 chars, upper and lower, no digit/punct
        result = validate_password(pw)
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_missing_multiple_character_types(self):
        pw = "weakpassword"  # 12 chars, all lower
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    # --- Multiple errors ---
    def test_multiple_errors_all_reported(self):
        pw = "short"  # 5 chars, all lower
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_all_errors_for_none(self):
        # Only "can't be blank" should be reported for None
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Edge cases ---
    def test_password_with_only_required_types_and_min_length(self):
        pw = "A" + "b" * 10 + "1"  # 12 chars, has upper, lower, digit
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_only_required_types_and_max_length(self):
        pw = "A" + "b" * 70 + "1"  # 72 chars
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_punctuation_instead_of_digit(self):
        pw = "A" + "b" * 10 + "!"  # 12 chars, has upper, lower, punctuation
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_digit_and_no_punctuation(self):
        pw = "A" + "b" * 10 + "9"  # 12 chars, has upper, lower, digit
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_multiple_failures_and_order(self):
        pw = "short"  # 5 chars, all lower
        result = validate_password(pw)
        errors = result[1]["password"]
        # Should include all relevant errors
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    # --- Output format ---
    def test_error_output_format_is_dict_with_list(self):
        pw = "alllowercasepw"
        result = validate_password(pw)
        assert isinstance(result, tuple)
        assert result[0] == "error"
        assert isinstance(result[1], dict)
        assert isinstance(result[1]["password"], list)
        assert all(isinstance(msg, str) for msg in result[1]["password"])

    def test_ok_output_format_is_dict_with_password(self, valid_password):
        result = validate_password(valid_password)
        assert isinstance(result, tuple)
        assert result[0] == "ok"
        assert isinstance(result[1], dict)
        assert result[1]["password"] == valid_password
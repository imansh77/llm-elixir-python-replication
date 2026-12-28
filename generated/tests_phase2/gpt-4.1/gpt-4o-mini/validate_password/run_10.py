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
        password = "A1b!c2d@e3f#"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_72_characters(self):
        password = "A" + "b" * 69 + "1!"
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
    def test_password_too_short_returns_length_error(self):
        password = "Abc1!def"
        assert len(password) < 12
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_too_long_returns_length_error(self):
        password = "A" + "b" * 71 + "1!"
        # 1 + 71 + 2 = 74
        assert len(password) == 74
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    # --- Character class errors ---
    def test_password_missing_lowercase(self):
        password = "ABCDEFGHIJKL1!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_missing_uppercase(self):
        password = "abcdefghijk1!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_password_missing_digit_and_punctuation(self):
        password = "AbcdefghijkL"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Multiple errors ---
    def test_password_multiple_errors(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_multiple_errors_length_and_classes(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors  # 'short' has lowercase
        assert len(errors) == 3

    def test_password_all_errors(self):
        password = ""
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4

    # --- Edge cases ---
    def test_password_exactly_12_characters(self):
        password = "Abcdefg1!Hij"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_characters(self):
        password = "A" + "b" * 69 + "1"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_classes_but_min_length(self):
        password = "A1bcdefghijk"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_classes_but_max_length(self):
        password = "A" + "b" * 69 + "1"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error message content and order ---
    def test_error_message_content_and_no_duplicates(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        # No duplicate messages
        assert len(errors) == len(set(errors))
        # All messages are strings
        assert all(isinstance(msg, str) for msg in errors)
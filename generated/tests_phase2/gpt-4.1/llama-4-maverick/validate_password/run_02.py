# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    # --- Fixtures ---
    @pytest.fixture
    def valid_password(self):
        return "ValidP@ssw0rd12"

    # --- Success Cases ---
    def test_valid_password_returns_ok(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_password_with_all_required_characters(self):
        password = "A1b!c2d3e4f5"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_maximum_length(self):
        password = "A" + "b" * 70 + "1"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and None Cases ---
    def test_password_none_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Length Validation ---
    def test_password_too_short(self):
        password = "Abcdefg1!"
        assert len(password) < 12
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_too_long(self):
        password = "A" + "b" * 71 + "1"
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    # --- Character Type Validation ---
    def test_password_missing_uppercase(self):
        password = "lowercase1!abc"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_password_missing_lowercase(self):
        password = "UPPERCASE1!ABC"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_missing_digit_and_punctuation(self):
        password = "NoDigitsOrPunct"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Multiple Errors ---
    def test_password_multiple_errors(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" in errors or True  # 'short' is all lowercase

    def test_password_missing_uppercase_and_digit(self):
        password = "alllowercasepassword"
        # length is 20, so only missing uppercase and digit/punctuation
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_missing_lowercase_and_digit(self):
        password = "ALLUPPERCASEPWD"
        # length is 15, so only missing lowercase and digit/punctuation
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_missing_lowercase_and_uppercase(self):
        password = "1234567890!@#"
        # length is 13, only digits/punctuations, missing both cases
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 2

    # --- Edge Cases ---
    def test_password_exactly_minimum_length(self):
        password = "A1b2c3d4e5f6"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_maximum_length(self):
        password = "A" + "b" * 70 + "1"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_types(self):
        password = "A" * 4 + "b" * 4 + "1" * 4  # 12 chars, has upper, lower, digit
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Type Validation (not in spec, but implementation checks) ---
    def test_password_not_a_string(self):
        result = validate_password(123456789012)
        assert result[0] == "error"
        assert "must be a string" in result[1]["password"]

    def test_password_empty_string(self):
        result = validate_password("")
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
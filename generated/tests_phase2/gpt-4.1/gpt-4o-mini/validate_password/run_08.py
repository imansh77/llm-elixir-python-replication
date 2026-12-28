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

    def test_empty_string_password_returns_length_and_character_errors(self):
        result = validate_password("")
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Length errors ---
    def test_password_too_short_returns_length_error(self):
        password = "Abc1!def"
        assert len(password) < 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    def test_password_too_long_returns_length_error(self):
        password = "A" + "b" * 71 + "1!"
        assert len(password) == 74
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    # --- Character class errors ---
    def test_password_missing_uppercase(self):
        password = "lowercase1!abc"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors

    def test_password_missing_lowercase(self):
        password = "UPPERCASE1!ABC"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors

    def test_password_missing_digit_and_punctuation(self):
        password = "NoDigitsOrPunct"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one digit or punctuation character" in errors

    # --- Multiple errors ---
    def test_password_multiple_errors(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors or "at least one upper case character" in errors or "at least one digit or punctuation character" in errors

    def test_password_missing_uppercase_and_digit(self):
        password = "lowercasepassword"
        assert len(password) >= 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_missing_lowercase_and_digit(self):
        password = "UPPERCASEONLYPW"
        assert len(password) >= 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_missing_lowercase_and_uppercase(self):
        password = "1234567890!@#"
        assert len(password) >= 12
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_missing_all_character_types_and_too_short(self):
        password = "123"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    # --- Edge cases for boundaries ---
    def test_password_exactly_12_characters_valid(self):
        password = "Abcdef1!Ghij"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_characters_valid(self):
        password = "A" + "b" * 69 + "1!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_just_below_min_length(self):
        password = "Abcdef1!Ghi"
        assert len(password) == 11
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors

    def test_password_just_above_max_length(self):
        password = "A" + "b" * 71 + "1!"
        assert len(password) == 74
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
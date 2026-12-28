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

    # --- Blank and None cases ---
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Length validation ---
    def test_password_too_short_returns_length_error(self):
        password = "Abc1!def"  # 8 chars
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_too_long_returns_length_error(self):
        password = "A" + "b" * 71 + "1!"  # 74 chars
        assert len(password) == 74
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    # --- Character class validation ---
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

    def test_password_missing_digit_but_has_punctuation(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_missing_punctuation_but_has_digit(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Multiple errors ---
    def test_password_multiple_errors(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_password_too_short_and_missing_classes(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    # --- Edge cases ---
    def test_password_exactly_12_characters_valid(self):
        password = "Abcdefg1!Hij"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_characters_valid(self):
        password = "A" + "b" * 69 + "1!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_classes_and_min_length(self):
        password = "A1bcdefghijk"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_errors(self):
        password = ""
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4

    # --- Output structure ---
    def test_error_output_structure(self):
        password = "abcdefghijk"  # 11 chars, missing uppercase, missing digit/punct
        result = validate_password(password)
        assert result[0] == "error"
        error_map = result[1]
        assert isinstance(error_map, dict)
        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert len(error_map["password"]) >= 1
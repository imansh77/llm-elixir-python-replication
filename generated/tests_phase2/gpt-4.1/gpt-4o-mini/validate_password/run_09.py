# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.fixture
def valid_password():
    # 12 chars, meets all requirements
    return "Abcdefg123!@"

@pytest.fixture
def long_valid_password():
    # 72 chars, meets all requirements
    return "A" + "b" * 35 + "1" + "C" + "d" * 32 + "!"

@pytest.fixture
def too_short_password():
    # 11 chars, meets all requirements except length
    return "Abcdef123!@"

@pytest.fixture
def too_long_password():
    # 73 chars, meets all requirements except length
    return "A" + "b" * 36 + "1" + "C" + "d" * 33 + "!"

class TestValidatePasswordSuccess:
    def test_valid_password_min_length(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_valid_password_max_length(self, long_valid_password):
        result = validate_password(long_valid_password)
        assert result == ("ok", {"password": long_valid_password})

    def test_valid_password_with_all_required_characters(self):
        password = "Zyxwvutsr1!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

class TestValidatePasswordBlankOrMissing:
    def test_password_none(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_not_a_string(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["must be a string"]})

class TestValidatePasswordLength:
    def test_password_too_short(self, too_short_password):
        result = validate_password(too_short_password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_too_long(self, too_long_password):
        result = validate_password(too_long_password)
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

class TestValidatePasswordComplexity:
    def test_missing_lowercase(self):
        password = "ABCDEFGHIJK1!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_missing_uppercase(self):
        password = "abcdefghijk1!"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_missing_digit_and_punctuation(self):
        password = "AbcdefghijkL"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_missing_digit_but_has_punctuation(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_missing_punctuation_but_has_digit(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

class TestValidatePasswordMultipleFailures:
    def test_multiple_failures(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_all_failures(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors  # 'short' has lowercase
        assert len(errors) == 3

    def test_length_and_type_failures(self):
        password = "ABCDEFGHIJK"  # 11 chars, only uppercase
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

class TestValidatePasswordEdgeCases:
    def test_password_exactly_12_chars(self):
        password = "A1bcdefghijK"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_chars(self):
        password = "A" + "b" * 34 + "1" + "C" + "d" * 33 + "!"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_types(self):
        password = "A1bcdefghijk"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_special_characters(self):
        password = "Aabcdefghi!?@#$%^&*_1"
        # Ensure length >= 12
        password = password.ljust(12, "a")
        result = validate_password(password)
        assert result == ("ok", {"password": password})
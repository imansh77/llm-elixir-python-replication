# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.fixture
def valid_password():
    # Meets all requirements: length, upper, lower, digit, punctuation
    return "ValidP@ssw0rd12"

class TestValidatePassword:
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password_returns_length_and_complexity_errors(self):
        result = validate_password("")
        # Should fail length, lower, upper, digit/punct
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4

    def test_password_too_short(self):
        pw = "Abc1!def"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        # This password has lower, upper, digit, punctuation, so only length error
        assert len(errors) == 1

    def test_password_too_long(self):
        pw = "A" * 73 + "b1!"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        # Has upper, lower, digit, punctuation, so only length error
        assert len(errors) == 1

    def test_password_missing_uppercase(self):
        pw = "validpassword1!"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert len(errors) == 1

    def test_password_missing_lowercase(self):
        pw = "VALIDPASSWORD1!"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert len(errors) == 1

    def test_password_missing_digit_and_punctuation(self):
        pw = "ValidPassword"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 1

    def test_password_missing_upper_and_digit(self):
        pw = "validpassword!"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors  # '!' is punctuation
        assert len(errors) == 1

    def test_password_missing_upper_and_punctuation(self):
        pw = "validpassword1"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors  # '1' is digit
        assert len(errors) == 1

    def test_password_missing_lower_and_digit(self):
        pw = "VALIDPASSWORD!"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" not in errors  # '!' is punctuation
        assert len(errors) == 1

    def test_password_missing_lower_and_punctuation(self):
        pw = "VALIDPASSWORD1"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" not in errors  # '1' is digit
        assert len(errors) == 1

    def test_password_missing_lower_and_upper(self):
        pw = "1234567890!@"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 2

    def test_password_missing_all_complexity(self):
        pw = "123456789012"
        result = validate_password(pw)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert len(errors) == 2

    def test_password_multiple_failures(self):
        pw = "short"
        result = validate_password(pw)
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one lower case character" not in errors  # 's','h','o','r','t' are lower
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_password_all_requirements_met(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_password_exactly_12_characters(self):
        pw = "Abcdef1!Ghij"
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_exactly_72_characters(self):
        pw = "A" * 24 + "b" * 24 + "1" * 23 + "!"
        # 24 + 24 + 23 + 1 = 72
        assert len(pw) == 72
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_only_required_special_characters(self):
        pw = "Abcdefghijk!"
        # 12 chars, has upper, lower, punctuation
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_only_required_digit(self):
        pw = "Abcdefghijk1"
        # 12 chars, has upper, lower, digit
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_password_with_each_allowed_punctuation(self, punct):
        pw = f"Abcdefghij{punct}1"
        # 13 chars, has upper, lower, digit, punctuation
        result = validate_password(pw)
        assert result == ("ok", {"password": pw})

    def test_password_with_multiple_errors(self):
        pw = "short"
        result = validate_password(pw)
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3
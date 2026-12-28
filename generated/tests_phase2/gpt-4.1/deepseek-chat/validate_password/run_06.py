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
        status, data = validate_password(valid_password)
        assert status == "ok"
        assert data == {"password": valid_password}

    def test_valid_password_with_72_characters(self):
        pw = "A" + "b" * 69 + "1!"
        # 1 upper, 69 lower, 1 digit, 1 punctuation = 72 chars
        assert len(pw) == 72
        status, data = validate_password(pw)
        assert status == "ok"
        assert data == {"password": pw}

    # --- Required field and blank cases ---
    def test_none_password_returns_blank_error(self):
        status, errors = validate_password(None)
        assert status == "error"
        assert errors == {"password": ["can't be blank"]}

    # --- Length validation ---
    def test_password_too_short(self):
        pw = "Abcdef1!x"  # 9 chars
        status, errors = validate_password(pw)
        assert status == "error"
        assert "should be at least 12 character(s)" in errors["password"]

    def test_password_too_long(self):
        pw = "A" + "b" * 70 + "1!"  # 1 + 70 + 2 = 73 chars
        assert len(pw) == 73
        status, errors = validate_password(pw)
        assert status == "error"
        assert "should be at most 72 character(s)" in errors["password"]

    # --- Character class validation ---
    def test_missing_uppercase(self):
        pw = "lowercase1!xpass"
        status, errors = validate_password(pw)
        assert status == "error"
        assert "at least one upper case character" in errors["password"]

    def test_missing_lowercase(self):
        pw = "UPPERCASE1!XPASS"
        status, errors = validate_password(pw)
        assert status == "error"
        assert "at least one lower case character" in errors["password"]

    def test_missing_digit_and_punctuation(self):
        pw = "NoDigitsOrPunct"
        status, errors = validate_password(pw)
        assert status == "error"
        assert "at least one digit or punctuation character" in errors["password"]

    def test_missing_digit_but_has_punctuation(self):
        pw = "PasswordWith!@#"
        # Has upper, lower, punctuation, no digit
        status, data = validate_password(pw)
        assert status == "ok"
        assert data == {"password": pw}

    def test_missing_punctuation_but_has_digit(self):
        pw = "PasswordWith123"
        # Has upper, lower, digit, no punctuation
        status, data = validate_password(pw)
        assert status == "ok"
        assert data == {"password": pw}

    # --- Multiple errors ---
    def test_multiple_errors_all_reported(self):
        pw = "short"
        status, errors = validate_password(pw)
        assert status == "error"
        # Should be too short, missing upper, missing digit/punct
        error_msgs = errors["password"]
        assert "should be at least 12 character(s)" in error_msgs
        assert "at least one upper case character" in error_msgs
        assert "at least one digit or punctuation character" in error_msgs

    def test_multiple_character_class_errors(self):
        pw = "weakpassword"
        status, errors = validate_password(pw)
        assert status == "error"
        error_msgs = errors["password"]
        assert "at least one upper case character" in error_msgs
        assert "at least one digit or punctuation character" in error_msgs
        assert "should be at least 12 character(s)" not in error_msgs  # It's 13 chars

    # --- Edge cases ---
    def test_password_exactly_12_characters(self):
        pw = "Abcdefg1!Xy"
        assert len(pw) == 12
        status, data = validate_password(pw)
        assert status == "ok"
        assert data == {"password": pw}

    def test_password_exactly_72_characters(self):
        pw = "A" + "b" * 69 + "1!"
        assert len(pw) == 72
        status, data = validate_password(pw)
        assert status == "ok"
        assert data == {"password": pw}

    def test_password_with_all_required_characters_at_edges(self):
        pw = "A" + "b" * 10 + "1"
        # 1 upper, 10 lower, 1 digit = 12 chars
        assert len(pw) == 12
        status, data = validate_password(pw)
        assert status == "ok"
        assert data == {"password": pw}

    def test_password_with_only_required_characters(self):
        pw = "A" + "b" * 10 + "!"
        # 1 upper, 10 lower, 1 punctuation = 12 chars
        assert len(pw) == 12
        status, data = validate_password(pw)
        assert status == "ok"
        assert data == {"password": pw}
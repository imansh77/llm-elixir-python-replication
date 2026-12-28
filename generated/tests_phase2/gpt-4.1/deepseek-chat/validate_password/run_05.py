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

    def test_password_with_length_12_and_all_requirements(self):
        password = "A1b2c3d4e5F!"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_length_72_and_all_requirements(self):
        base = "A1b2c3d4e5F!"
        repeat_count = (72 // len(base))
        password = (base * repeat_count)[:72]
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Blank and type errors ---
    def test_password_none_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_not_a_string_returns_type_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["must be a string"]})

    # --- Length errors ---
    def test_password_too_short_returns_length_error(self):
        password = "A1b2c3d4F!"
        assert len(password) < 12
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    def test_password_too_long_returns_length_error(self):
        password = "A1b2c3d4e5F!" * 7  # 12*7=84 > 72
        assert len(password) > 72
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in result[1]["password"]

    # --- Character class errors ---
    def test_password_missing_lowercase(self):
        password = "A1B2C3D4E5F!"
        assert not any(c.islower() for c in password)
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_missing_uppercase(self):
        password = "a1b2c3d4e5f!"
        assert not any(c.isupper() for c in password)
        result = validate_password(password)
        assert "at least one upper case character" in result[1]["password"]

    def test_password_missing_digit_and_punctuation(self):
        password = "Abcdefghijkl"
        assert not any(c.isdigit() or c in "!?@#$%^&*_" for c in password)
        result = validate_password(password)
        assert "at least one digit or punctuation character" in result[1]["password"]

    # --- Multiple errors ---
    def test_password_multiple_errors(self):
        password = "short"
        result = validate_password(password)
        errors = result[1]["password"]
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors or any(c.islower() for c in password)

    def test_password_missing_all_character_types(self):
        password = "abcdefghijkz"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "should be at least 12 character(s) and at most 72 character(s)" not in errors

    def test_password_missing_upper_and_digit(self):
        password = "abcdefghijkz"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_missing_lower_and_digit(self):
        password = "ABCDEFGHIJKZ"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_missing_lower_and_upper(self):
        password = "1234567890!@"
        result = validate_password(password)
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    # --- Edge: password with only required minimums ---
    def test_password_with_exactly_one_of_each_required_type(self):
        password = "Aabcdefghij1"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: password with only punctuation as digit/punctuation ---
    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_password_with_punctuation_as_digit_requirement(self, punct):
        password = f"Aaabcdefgh{punct}"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: password with only digit as digit/punctuation ---
    def test_password_with_digit_as_digit_requirement(self):
        password = "Aaabcdefgh1"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: password with only underscore as punctuation ---
    def test_password_with_underscore_as_punctuation(self):
        password = "Aaabcdefgh_"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})
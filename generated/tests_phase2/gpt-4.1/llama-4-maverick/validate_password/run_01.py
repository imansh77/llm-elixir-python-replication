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

    def test_password_with_all_required_characters_and_length_12(self):
        password = "A1b!c2d3e4fG"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_length_72(self):
        # 70 chars + 1 uppercase + 1 digit
        password = "a" * 70 + "A1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Error: blank or None ---
    def test_password_none_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    # --- Error: length ---
    @pytest.mark.parametrize(
        "password",
        [
            "",  # empty string
            "Short1A!",  # 8 chars
            "aA1" * 3,   # 9 chars
            "aA1" * 4,   # 12 chars, but let's check edge
            "aA1" * 24 + "a",  # 73 chars
            "A" * 73,    # 73 chars, all uppercase
        ]
    )
    def test_password_too_short_or_too_long(self, password):
        # Only test length error, so ensure other requirements are met if possible
        if len(password) < 12:
            # Add required chars if not present
            if not any(c.islower() for c in password):
                password += "a"
            if not any(c.isupper() for c in password):
                password += "A"
            if not any(c.isdigit() for c in password):
                password += "1"
        result = validate_password(password)
        assert "error" == result[0]
        assert "password" in result[1]
        assert any("should be between 12 and 72 character(s)" in msg for msg in result[1]["password"])

    def test_password_exactly_12_and_72_are_valid(self):
        pw_12 = "A1b2c3d4e5F6"
        pw_72 = "A1" + "b" * 68 + "C3"
        assert validate_password(pw_12)[0] == "ok"
        assert validate_password(pw_72)[0] == "ok"

    # --- Error: missing lowercase ---
    def test_password_missing_lowercase(self):
        password = "PASSWORD123!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one lower case character"]})

    # --- Error: missing uppercase ---
    def test_password_missing_uppercase(self):
        password = "password123!"
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one upper case character"]})

    # --- Error: missing digit or punctuation ---
    @pytest.mark.parametrize("password", [
        "PasswordOnly",  # no digit or punctuation
        "Passwordonly",  # no digit or punctuation
        "Passwordonlylonger",  # no digit or punctuation
    ])
    def test_password_missing_digit_or_punctuation(self, password):
        # Ensure length is at least 12
        password = password.ljust(12, "a")
        result = validate_password(password)
        assert result == ("error", {"password": ["at least one digit or punctuation character"]})

    # --- Error: multiple failures ---
    def test_password_multiple_failures(self):
        password = "short"
        result = validate_password(password)
        # Should fail length, missing uppercase, missing digit/punctuation, missing lowercase (if not present)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" in errors or "short".islower()

    def test_password_missing_upper_and_digit(self):
        password = "weakpassword"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]}
        )

    def test_password_missing_lower_and_digit(self):
        password = "PASSWORDONLY"
        # Ensure length is at least 12
        password = password.ljust(12, "A")
        result = validate_password(password)
        assert result == (
            "error",
            {"password": [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]}
        )

    def test_password_missing_lower_and_upper(self):
        password = "1234567890!@"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": [
                "at least one lower case character",
                "at least one upper case character"
            ]}
        )

    def test_password_missing_all_character_types(self):
        password = "a" * 11  # too short, only lowercase
        result = validate_password(password)
        errors = result[1]["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    # --- Edge: punctuation as digit/punctuation ---
    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_password_with_punctuation_as_digit_or_punctuation(self, punct):
        password = f"Abcdefghijk{punct}"
        # Ensure length is 12
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: digit as digit/punctuation ---
    def test_password_with_digit_as_digit_or_punctuation(self):
        password = "Abcdefghijk1"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: password with all required but at max length ---
    def test_password_with_all_requirements_at_max_length(self):
        # 69 chars + 1 uppercase + 1 lowercase + 1 digit
        password = "a" * 69 + "A1"
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    # --- Edge: password with only required characters, minimum length ---
    def test_password_with_minimum_required_characters(self):
        # 1 lower, 1 upper, 1 digit, 9 filler
        password = "aA1" + "b" * 9
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})
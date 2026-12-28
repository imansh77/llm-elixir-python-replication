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
    return "A" + "b" * 35 + "1" * 35

@pytest.fixture
def too_long_password():
    # 73 chars, meets all requirements except length
    return "A" + "b" * 36 + "1" * 36

class TestValidatePassword:
    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_empty_string_password_returns_blank_error(self):
        result = validate_password("")
        assert result == ("error", {"password": ["can't be blank"]})

    def test_non_string_password_returns_blank_error(self):
        result = validate_password(123456789012)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_password_too_short(self):
        # 11 chars, meets all other requirements
        password = "Abcdef123!@"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["should be at least 12 character(s)"]}
        )

    def test_password_too_long(self, too_long_password):
        result = validate_password(too_long_password)
        assert result == (
            "error",
            {"password": ["should be at most 72 character(s)"]}
        )

    def test_password_missing_lowercase(self):
        password = "ABCDEFGHIJKL1!"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one lower case character"]}
        )

    def test_password_missing_uppercase(self):
        password = "abcdefghijk1!"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one upper case character"]}
        )

    def test_password_missing_digit_and_punctuation(self):
        password = "AbcdefghijkL"
        result = validate_password(password)
        assert result == (
            "error",
            {"password": ["at least one digit or punctuation character"]}
        )

    def test_password_missing_digit_but_has_punctuation(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        # Should be valid, as punctuation is present
        assert result[0] == "ok"
        assert result[1] == {"password": password}

    def test_password_missing_punctuation_but_has_digit(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        # Should be valid, as digit is present
        assert result[0] == "ok"
        assert result[1] == {"password": password}

    def test_password_multiple_failures(self):
        # Too short, no uppercase, no digit/punctuation
        password = "weakpass"
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "should be at least 12 character(s)",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_password_multiple_failures_length_and_case(self):
        # Too short, no uppercase
        password = "weakpassword"
        result = validate_password(password)
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )

    def test_valid_password(self, valid_password):
        result = validate_password(valid_password)
        assert result == ("ok", {"password": valid_password})

    def test_valid_password_with_all_required_characters(self):
        password = "StrongP@ssw0rd!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_at_max_length(self, long_valid_password):
        result = validate_password(long_valid_password)
        assert result == ("ok", {"password": long_valid_password})

    @pytest.mark.parametrize(
        "password",
        [
            "A" * 12,  # only uppercase, missing lower and digit/punct
            "a" * 12,  # only lowercase, missing upper and digit/punct
            "1" * 12,  # only digit, missing upper and lower
            "!" * 12,  # only punctuation, missing upper and lower
        ]
    )
    def test_passwords_with_only_one_character_type(self, password):
        result = validate_password(password)
        errors = []
        if not any(c.islower() for c in password):
            errors.append("at least one lower case character")
        if not any(c.isupper() for c in password):
            errors.append("at least one upper case character")
        if not any(c.isdigit() or c in '!?@#$%^&*_' for c in password):
            errors.append("at least one digit or punctuation character")
        assert result == ("error", {"password": errors})

    def test_password_with_all_required_types_and_edge_punctuation(self):
        # Uses all allowed punctuation
        for punct in "!?@#$%^&*_":
            password = f"Aa1{'b' * 8}{punct}"
            assert len(password) >= 12
            result = validate_password(password)
            assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        # Unicode letters should not count as upper/lower/digit/punct
        password = "密码密码密码密码密码密码"
        result = validate_password(password)
        # Should fail all character type checks
        assert result == (
            "error",
            {
                "password": [
                    "at least one lower case character",
                    "at least one upper case character",
                    "at least one digit or punctuation character"
                ]
            }
        )
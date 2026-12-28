"""Comprehensive pytest test cases for validate_password function."""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password values."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")

        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordTypeValidation:
    """Tests for non-string password inputs."""

    @pytest.mark.parametrize(
        "invalid_password",
        [123456789012, 12.5, True, False, [], {}, ("StrongP@ssw0rd!",)],
    )
    def test_non_string_password_returns_error(self, invalid_password):
        status, result = validate_password(invalid_password)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_shorter_than_minimum_length(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_at_minimum_length_is_valid(self):
        password = "StrongP@ss1!"  # exactly 12 characters
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_one_character_below_minimum_length(self):
        password = "StrongP@ss1"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_at_maximum_length_is_valid(self):
        password = "Aa1!" + "a" * 68  # exactly 72 characters
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_longer_than_maximum_length(self):
        password = "Aa1!" + "a" * 69  # 73 characters
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_uppercase_character(self):
        password = "weakpassword1!"

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_lowercase_character(self):
        password = "WEAKPASSWORD1!"

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_digit_or_punctuation(self):
        password = "WeakPasswordOnly"

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_uppercase_and_digit_punctuation(self):
        password = "weakpassword"

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    @pytest.mark.parametrize(
        "special_char",
        ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"],
    )
    def test_various_punctuation_characters_satisfy_complexity(self, special_char):
        password = f"StrongPassword{special_char}"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_various_digit_characters_satisfy_complexity(self, digit):
        password = f"StrongPassword{digit}"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios with multiple validation failures."""

    def test_all_errors_present_short_no_upper_no_special(self):
        password = "weak"

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_short_and_missing_lowercase(self):
        password = "WEAK1!"

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one lower case character",
        ]

    def test_only_digits_fails_multiple_checks(self):
        password = "123456789012"

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "at least one lower case character",
            "at least one upper case character",
        ]

    def test_only_uppercase_letters_fails_multiple_checks(self):
        password = "ABCDEFGHIJKL"

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "at least one lower case character",
            "at least one digit or punctuation character",
        ]

    def test_only_lowercase_letters_fails_multiple_checks(self):
        password = "abcdefghijkl"

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordSuccess:
    """Tests for successful validations."""

    def test_strong_password_is_valid(self):
        password = "StrongP@ssw0rd!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "StrongP@ssw0rd!"

        _, result = validate_password(password)

        assert result["password"] == password
        assert result["password"] is password

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "MyValidPass123",
            "AnotherGood1#Pass",
            "Complex_Pass99",
            "Valid1Password!",
        ],
    )
    def test_various_valid_passwords(self, password):
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_only_whitespace_fails_complexity(self):
        password = " " * 12

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_unicode_characters(self):
        password = "Strong😀Pass1!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_spaces_but_valid_complexity(self):
        password = "Strong Pass 1!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_error_map_structure_is_dict_with_list_of_strings(self):
        status, result = validate_password("weak")

        assert status == "error"
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_success_tuple_structure(self):
        password = "StrongP@ssw0rd!"

        result = validate_password(password)

        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "ok"
        assert isinstance(result[1], dict)

    def test_error_tuple_structure(self):
        result = validate_password(None)

        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "error"
        assert isinstance(result[1], dict)

    def test_password_with_all_allowed_special_characters(self):
        password = "Strong!?@#$%^&*_1"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_boundary_of_lower_and_upper(self):
        password = "Aa1234567890"  # exactly 12 chars, meets all rules

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}
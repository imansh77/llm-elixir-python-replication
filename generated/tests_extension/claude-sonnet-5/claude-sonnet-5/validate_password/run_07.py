"""Comprehensive pytest test suite for validate_password function."""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        # AAA: Arrange (input), Act, Assert
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_input_int_returns_error(self):
        status, result = validate_password(12345678901234)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_input_list_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_input_dict_returns_error(self):
        status, result = validate_password({"password": "StrongP@ssw0rd!"})

        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!Aa1!Aa1"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!Aa1!Aa1!"  # 12 characters
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" * 18  # 72 characters
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length_check(self):
        password = "Aa1!" * 18 + "A"  # 73 characters
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_way_too_long_fails(self):
        password = "Aa1!" * 100  # 400 characters

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password character complexity constraints."""

    def test_missing_lowercase_returns_error(self):
        password = "STRONGP@SSW0RD!"  # no lowercase, valid length

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        password = "strongp@ssw0rd!"  # no uppercase, valid length

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        password = "StrongPasswordOnly"  # no digit/punct, valid length

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_no_upper_no_digit(self):
        password = "weakpassword"  # 12 chars, all lowercase

        status, result = validate_password(password)

        assert status == "error"
        assert result == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_char_satisfies_requirement(self, special_char):
        password = f"StrongPassword{special_char}"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_each_digit_satisfies_requirement(self, digit):
        password = f"StrongPassword{digit}"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unsupported_special_char_fails_complexity(self):
        # '-' is not in the allowed set [!?@#$%^&*_0-9]
        password = "StrongPassword-"

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios producing multiple simultaneous errors."""

    def test_short_and_missing_upper_and_digit(self):
        password = "weak"  # too short, no upper, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_complexity_errors_with_valid_length(self):
        password = "111111111111"  # 12 chars, all digits

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_only_uppercase_letters(self):
        password = "ABCDEFGHIJKL"  # 12 chars, all uppercase

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_too_short_and_all_complexity_errors(self):
        password = "aaaa"  # too short, no upper, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert len(errors) == 3
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "MyP@ssword123"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Abcdefghij1!"  # exactly 12 chars, meets all rules

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_all_character_types(self):
        password = "Aa1!Bb2@Cc3#"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_spaces_included(self):
        password = "Strong Pass 1!"  # spaces allowed, meets requirements

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_unicode_characters_in_valid_password(self):
        password = "StrongP@ssw0rdé"  # unicode char plus valid complexity

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnTypes:
    """Tests verifying the structural correctness of the return value."""

    def test_returns_tuple_on_success(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_returns_tuple_on_error(self):
        result = validate_password(None)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)

        assert status == "error"

    def test_error_map_has_password_key_as_list(self):
        _, result = validate_password("weak")

        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_success_map_has_password_key_as_string(self):
        _, result = validate_password("StrongP@ssw0rd!")

        assert "password" in result
        assert isinstance(result["password"], str)
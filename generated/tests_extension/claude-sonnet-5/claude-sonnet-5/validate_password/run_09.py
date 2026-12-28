"""Comprehensive pytest test cases for validate_password function."""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_integer_returns_error(self):
        status, result = validate_password(12345678901234)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_list_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_dict_returns_error(self):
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
        password = "Aa1!aaaaaaa"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!aaaaaaaa"  # 12 characters
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # 72 characters
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length_check(self):
        password = "Aa1!" + "a" * 69  # 73 characters
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_much_too_long_fails(self):
        password = "Aa1!" + "a" * 200

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        status, result = validate_password("STRONGP@SSW0RD!")

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        status, result = validate_password("strongp@ssw0rd!")

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        status, result = validate_password("StrongPasswordOnly")

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_no_upper_no_digit(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert result == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_only_digits_fails_upper_and_lower(self):
        status, result = validate_password("123456789012")

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]

    def test_only_uppercase_fails_lower_and_digit(self):
        status, result = validate_password("ABCDEFGHIJKL")

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one upper case character" not in result["password"]

    def test_only_lowercase_fails_upper_and_digit(self):
        status, result = validate_password("abcdefghijkl")

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_password_with_only_special_and_digits_fails_letters(self):
        status, result = validate_password("123456!@#$%^")

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]

    @pytest.mark.parametrize("symbol", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_satisfies_digit_requirement(self, symbol):
        password = f"Abcdefghijk{symbol}"
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_each_digit_satisfies_digit_requirement(self, digit):
        password = f"Abcdefghijk{digit}"
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_disallowed_special_character_does_not_satisfy_requirement(self):
        # '(' is not in the allowed set [!?@#$%^&*_0-9]
        password = "Abcdefghijk("

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_short_and_missing_uppercase(self):
        status, result = validate_password("weak1!")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_short_and_missing_all_complexity_types(self):
        status, result = validate_password("weak")

        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_all_letters_no_case_variety_no_digit_short(self):
        status, result = validate_password("a")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_error_message_order_is_consistent(self):
        status, result = validate_password("short")

        assert status == "error"
        expected_order = [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]
        assert result["password"] == expected_order


class TestValidatePasswordSuccess:
    """Tests for successful password validation scenarios."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_password_unmodified_on_success(self):
        password = "AnotherStr0ng!Pass"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password(self):
        password = "Aa1!aaaaaaaa"  # exactly 12 chars, all requirements met

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "Aa1!" + "a" * 68  # exactly 72 chars

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_all_character_types_and_extra_length(self):
        password = "Sup3rS3cur3P@ssword!!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters_but_valid_ascii_requirements(self):
        # Contains unicode plus all required ascii character classes
        password = "Passw0rd!ñÜ"
        # Ensure length meets minimum
        if len(password) < 12:
            password += "x" * (12 - len(password))

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_whitespace_included(self):
        password = "Strong P@ss1"  # includes a space, 12 chars

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnTypes:
    """Tests to ensure the function returns proper types and structures."""

    def test_returns_tuple(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert isinstance(status, str)

    def test_failure_status_is_error_string(self):
        status, _ = validate_password(None)

        assert status == "error"
        assert isinstance(status, str)

    def test_success_data_is_dict_with_password_key(self):
        _, data = validate_password("StrongP@ssw0rd!")

        assert isinstance(data, dict)
        assert "password" in data
        assert isinstance(data["password"], str)

    def test_error_data_is_dict_with_password_key_list_value(self):
        _, data = validate_password(None)

        assert isinstance(data, dict)
        assert "password" in data
        assert isinstance(data["password"], list)
        assert all(isinstance(msg, str) for msg in data["password"])
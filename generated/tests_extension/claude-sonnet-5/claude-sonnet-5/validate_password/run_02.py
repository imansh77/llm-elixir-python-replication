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

    def test_non_string_integer_password_returns_error(self):
        status, result = validate_password(12345678901234)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_list_password_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_dict_password_returns_error(self):
        status, result = validate_password({"password": "StrongP@ssw0rd!"})

        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails_length(self):
        password = "Ab1!Ab1!Ab1"  # 11 chars
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length(self):
        password = "Ab1!Ab1!Ab1!"  # 12 chars
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length(self):
        password = "A" + "b" * 69 + "1!"  # 72 chars total
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length(self):
        password = "A" + "b" * 70 + "1!"  # 73 chars total
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_very_long_fails_length(self):
        password = "A" * 100 + "b1!"

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        password = "STRONGP@SSW0RD!"  # no lowercase

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        password = "weakpassword1!"  # no uppercase

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        password = "WeakPasswordOnly"  # no digit or punctuation

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_no_uppercase_no_digit_returns_two_errors(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert len(result["password"]) == 2

    def test_all_complexity_missing_only_lowercase_present(self):
        # Only lowercase satisfied, missing uppercase and digit/punct
        password = "onlylowercaseletters"

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_digit_satisfies_complexity_requirement(self):
        password = "StrongPassword1"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_punctuation_satisfies_complexity_requirement(self):
        password = "StrongPassword!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("punct_char", list("!?@#$%^&*_"))
    def test_each_punctuation_char_satisfies_requirement(self, punct_char):
        password = f"StrongPassword{punct_char}"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit_char", list("0123456789"))
    def test_each_digit_char_satisfies_requirement(self, digit_char):
        password = f"StrongPassword{digit_char}"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple validation failures."""

    def test_too_short_and_missing_uppercase(self):
        password = "weak1!"  # too short, no uppercase

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_too_short_missing_uppercase_missing_digit(self):
        password = "weakpass"  # too short, no uppercase, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_all_lowercase_too_short(self):
        password = "short"

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_uppercase_too_long_missing_lowercase_and_digit(self):
        password = "A" * 80  # too long, no lowercase, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "AnotherStr0ngPass!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Abcdefghij1!"  # exactly 12 chars, all requirements met

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_all_character_types_mixed(self):
        password = "Aa1!Aa1!Aa1!Aa1!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_long_valid_password(self):
        password = "A" * 30 + "a" * 30 + "1!" * 6  # 72 chars

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnTypes:
    """Tests to ensure correct return types and structure."""

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_string_ok(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_string_error(self):
        status, _ = validate_password(None)

        assert status == "error"
        assert isinstance(status, str)

    def test_success_result_is_dict_with_password_key(self):
        _, result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], str)

    def test_error_result_is_dict_with_password_key_list_value(self):
        _, result = validate_password(None)

        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_whitespace_only_password_too_short(self):
        password = "   "

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_with_unicode_characters(self):
        password = "StrongPäss0rd!"  # contains unicode character

        status, result = validate_password(password)

        # ä does not match [a-z] or [A-Z] explicitly in regex,
        # but other lowercase/uppercase/digit present
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_special_characters_and_numbers(self):
        password = "123456789!@#"  # 12 chars, digits and punctuation only

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_with_spaces_in_middle(self):
        password = "Strong Pass1!"  # contains space, otherwise valid

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_case_sensitivity_for_letters(self):
        password = "ABCDEFGHIJ1!"  # all uppercase, digit/punct present

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
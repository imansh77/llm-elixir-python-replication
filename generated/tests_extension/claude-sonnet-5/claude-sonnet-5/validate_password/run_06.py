"""Comprehensive pytest test suite for validate_password function."""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or blank password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_message_content(self):
        _, result = validate_password(None)

        assert "can't be blank" in result["password"]
        assert len(result["password"]) == 1


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_shorter_than_12_chars_fails(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails_length(self):
        password = "Aa1!aaaaaaa"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length(self):
        password = "Aa1!aaaaaaaa"  # 12 characters
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length(self):
        password = "Aa1!" + "a" * 68  # 72 characters total
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_longer_than_72_chars_fails(self):
        password = "Aa1!" + "a" * 69  # 73 characters
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_much_longer_than_72_chars_fails(self):
        password = "Aa1!" + "a" * 200

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

    def test_missing_lowercase_fails(self):
        password = "STRONGP@SSW0RD!"  # no lowercase

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_fails(self):
        password = "weakp@ssw0rd!"  # no uppercase

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_fails(self):
        password = "NoDigitsOrPunct"  # only letters, but also too short check

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_all_complexity_requirements_met_passes(self):
        password = "StrongP@ssw0rd!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_digit_satisfies_complexity(self):
        password = "PasswordWith123"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_punctuation_satisfies_complexity(self):
        password = "PasswordWith!@#"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_character_satisfies_complexity(self, special_char):
        password = f"PasswordAbc{special_char}defgh"
        # Ensure length constraint met
        assert len(password) >= 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_each_digit_satisfies_complexity(self, digit):
        password = f"PasswordAbc{digit}defgh"
        assert len(password) >= 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation errors."""

    def test_weak_password_no_uppercase_no_digit_punct(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]
        assert "should be at least 12 character(s)" not in result["password"]

    def test_short_password_missing_all_complexity(self):
        password = "short"  # too short, no upper, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_errors_present_for_bad_short_password(self):
        password = "1234567890"  # digits only, 10 chars: too short, no upper, no lower

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        # Contains digits, so this error should NOT appear
        assert "at least one digit or punctuation character" not in errors

    def test_uppercase_only_short_password_all_errors(self):
        password = "ABC"  # too short, no lower, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_error_order_matches_specification(self):
        """Errors should appear in a consistent order: length, lower, upper, digit/punct."""
        password = "abc"  # too short, no upper, no digit/punct, has lower

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        expected_order = [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]
        assert errors == expected_order


class TestValidatePasswordSuccess:
    """Tests for successful password validation scenarios."""

    def test_strong_password_passes(self):
        password = "StrongP@ssw0rd!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ssw0rd"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password(self):
        password = "Aa1!aaaaaaaa"  # exactly 12 chars, meets all requirements

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "Aa1!" + "b" * 68  # exactly 72 chars

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_complex_realistic_password(self):
        password = "Tr0ub4dor&3xample"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_special_and_alpha_no_explicit_digit(self):
        password = "SecurePassword!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnType:
    """Tests verifying the structural correctness of the return value."""

    def test_success_return_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_is_tuple(self):
        result = validate_password(None)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)

        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_has_password_key(self):
        _, result = validate_password("short")

        assert "password" in result
        assert isinstance(result, dict)

    def test_error_map_password_value_is_list(self):
        _, result = validate_password("short")

        assert isinstance(result["password"], list)

    def test_error_map_list_contains_strings(self):
        _, result = validate_password("short")

        for error in result["password"]:
            assert isinstance(error, str)

    def test_success_map_password_value_is_string(self):
        _, result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result["password"], str)


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_whitespace_only(self):
        password = "            "  # 12 spaces, no letters/digits/punct

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!ü"

        status, result = validate_password(password)

        # Should pass since it has upper, lower, digit, and meets length
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_numbers_and_symbols(self):
        password = "123456!@#$%^"  # no letters at all

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_password_all_same_character_type_fails_multiple(self):
        password = "aaaaaaaaaaaa"  # lowercase only, 12 chars

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors
        assert "should be at least 12 character(s)" not in errors

    def test_password_with_leading_trailing_whitespace_counts_in_length(self):
        password = "  StrongP@ss1  "  # includes spaces but meets requirements

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_non_string_integer_password(self):
        status, result = validate_password(12345678901234)  # type: ignore

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_list_password(self):
        status, result = validate_password(["a", "b"])  # type: ignore

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_password_with_only_punctuation_chars_from_allowed_set(self):
        password = "Abc!?@#$%^de"  # 12 chars, has upper, lower, punctuation

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_boundary_just_under_minimum_length(self):
        password = "Aa1!aaaaaaa"  # 11 characters exactly

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_boundary_just_over_maximum_length(self):
        password = "Aa1!" + "a" * 69  # 73 characters exactly

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
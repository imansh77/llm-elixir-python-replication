"""
Comprehensive pytest test cases for validate_password function.

The implementation under test is located in implementation.py within
the same directory.
"""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing / None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_has_single_message(self):
        _, result = validate_password(None)

        assert len(result["password"]) == 1
        assert result["password"][0] == "can't be blank"


class TestValidatePasswordLength:
    """Tests concerning length constraints (12 to 72 characters)."""

    def test_password_shorter_than_minimum_length(self):
        password = "Ab1!short"  # 9 characters, too short
        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails_length(self):
        password = "Ab1!Ab1!Ab1"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length(self):
        password = "Ab1!Ab1!Ab1!"  # 12 characters, meets complexity too
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length(self):
        # Build a 72-character password satisfying all complexity rules.
        base = "Ab1!" * 18  # 4 * 18 = 72 chars
        assert len(base) == 72

        status, result = validate_password(base)

        assert status == "ok"
        assert result == {"password": base}

    def test_password_longer_than_maximum_length(self):
        base = "Ab1!" * 19  # 76 characters, too long
        assert len(base) == 76

        status, result = validate_password(base)

        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_73_chars_fails_length(self):
        password = "Ab1!" * 18 + "X"  # 73 characters
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_empty_string_password_fails_multiple_validations(self):
        status, result = validate_password("")

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordComplexity:
    """Tests concerning character class requirements."""

    def test_missing_lowercase_character(self):
        password = "STRONGP@SSW0RD!"  # no lowercase
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_character(self):
        password = "strongp@ssw0rd!"  # no uppercase
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_character(self):
        password = "StrongPasswordOnly"  # only letters
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_no_uppercase_no_digit_punct(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_password_with_only_uppercase_and_lowercase_fails_digit_check(self):
        password = "OnlyLettersHereABC"
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]
        assert "at least one upper case character" not in result["password"]

    @pytest.mark.parametrize("punctuation_char", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_character_satisfies_requirement(self, punctuation_char):
        password = f"Abcdefghijkl{punctuation_char}"  # 13 chars, has lower/upper/punct
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit_char", list("0123456789"))
    def test_each_digit_satisfies_requirement(self, digit_char):
        password = f"Abcdefghijkl{digit_char}"  # 13 chars
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_unallowed_special_character_does_not_satisfy_digit_punct_requirement(self):
        # Uses a special character not in the allowed set: []{}
        password = "Abcdefghijkl["
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "Unmodified123!"
        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "AnotherGood1Pass!",
            "Complex#Pass1234",
            "MyS3cur3P@ssword",
            "Test_Password123",
        ],
    )
    def test_various_valid_passwords(self, password):
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple simultaneous failures."""

    def test_short_password_missing_all_complexity(self):
        password = "abc"  # too short, no upper, no digit/punct
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_uppercase_short_password(self):
        password = "SHORT"  # too short, no lower, no digit/punct
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_only_digits_password(self):
        password = "123456789012"  # 12 chars, digits only
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_error_order_matches_length_then_complexity_checks(self):
        password = "abc"
        status, result = validate_password(password)

        assert status == "error"
        # Ensure the length error appears before complexity errors
        errors = result["password"]
        assert errors.index("should be at least 12 character(s)") < errors.index(
            "at least one upper case character"
        )


class TestValidatePasswordReturnTypes:
    """Tests validating overall structure and types of returned values."""

    def test_return_is_tuple(self):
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

    def test_error_map_is_dict_with_list_values(self):
        _, result = validate_password("weak")

        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_success_map_is_dict_with_string_value(self):
        password = "StrongP@ssw0rd!"
        _, result = validate_password(password)

        assert isinstance(result, dict)
        assert "password" in result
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
        password = "StrongPässw0rd!"  # contains unicode char, still valid ASCII checks
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_leading_trailing_spaces_still_validated_as_is(self):
        password = "  StrongP@ss1  "  # spaces included, length depends on exact count
        status, result = validate_password(password)

        # Length of this password is 15 characters, meets min length
        assert len(password) == 15
        assert status == "ok"
        assert result == {"password": password}

    def test_password_that_is_exactly_minimum_with_missing_upper(self):
        password = "abcdefghijk1"  # 12 chars, no uppercase
        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == ["at least one upper case character"]

    def test_password_boundary_just_above_max_with_all_complexity(self):
        password = ("Ab1!" * 18) + "X"  # 73 chars, has all complexity but too long
        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == ["should be at most 72 character(s)"]
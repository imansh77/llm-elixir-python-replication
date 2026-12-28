"""
Comprehensive pytest test cases for validate_password function.
"""
import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or blank password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_returns_error(self):
        status, result = validate_password("")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_whitespace_only_returns_error(self):
        status, result = validate_password("   ")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_input_returns_error(self):
        status, result = validate_password(12345)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_list_input_returns_error(self):
        status, result = validate_password(["password"])
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length-related validation rules."""

    def test_too_short_password_returns_length_error(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_exactly_11_characters_fails(self):
        password = "Abcdefg1!23"  # 11 characters
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_exactly_12_characters_passes_length_check(self):
        password = "Abcdefgh1!23"  # 12 characters
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_exactly_72_characters_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # total length 72
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_73_characters_fails_length_check(self):
        password = "Aa1!" + "a" * 69  # total length 73
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_very_long_password_returns_length_error(self):
        password = "A" * 100 + "a1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_uppercase_and_digit_punct(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_missing_lowercase_only(self):
        password = "STRONGP@SSW0RD"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_only(self):
        password = "strongp@ssw0rd"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_only(self):
        password = "StrongPassword"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_all_complexity_missing_only_lowercase(self):
        password = "aaaaaaaaaaaa"  # only lowercase, 12 chars
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_digit_satisfies_complexity(self):
        password = "Password1234"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_punctuation_satisfies_complexity(self):
        password = "Passwordabc!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("punct", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_allowed_punctuation_character(self, punct):
        password = f"Abcdefghij{punct}k"  # 12 chars, has upper/lower and punct
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_passes(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_minimum_valid_password(self):
        password = "Abcdefgh1!23"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert result["password"] == password
        assert result["password"] is password

    def test_password_with_unicode_characters(self):
        # Ensure unicode letters count correctly for upper/lower detection
        password = "StrongPäss0rd!!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for cases with multiple simultaneous validation failures."""

    def test_short_and_no_uppercase(self):
        password = "weakpass1!"  # 10 chars, no uppercase
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_short_no_upper_no_digit_punct(self):
        password = "weak"  # short, all lowercase
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_no_upper_no_digit_punct_but_correct_length(self):
        password = "weakpassword"  # 12 chars, all lowercase
        status, result = validate_password(password)
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_too_long_and_missing_lowercase(self):
        password = "A" * 80 + "1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]

    def test_all_criteria_fail_except_blank(self):
        password = "a" * 5  # too short, no upper, no digit/punct
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors


class TestValidatePasswordReturnStructure:
    """Tests to verify the overall structure and type of the return value."""

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_error_status_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_error_result_is_dict_with_list_values(self):
        _, result = validate_password("weak")
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_success_result_is_dict_with_string_value(self):
        password = "StrongP@ssw0rd!"
        _, result = validate_password(password)
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], str)


class TestValidatePasswordEdgeCases:
    """Additional edge cases for boundary and special conditions."""

    def test_password_with_only_punctuation_and_digits_no_letters(self):
        password = "123456789!@#"  # 12 chars, no letters at all
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_password_with_spaces_inside(self):
        password = "Strong Pass1!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_leading_trailing_spaces_but_not_blank(self):
        password = "  StrongP@ss1  "
        status, result = validate_password(password)
        # Not blank since strip() != '', full string used for validation
        assert status == "ok"
        assert result["password"] == password

    def test_password_with_tab_and_newline_characters(self):
        password = "Strong\tPass1!\n"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password

    def test_password_only_special_characters_and_length_ok_but_missing_case(self):
        password = "!@#$%^&*_012"  # 12 chars, digits/punct only
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]
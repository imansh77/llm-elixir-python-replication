"""
Comprehensive pytest test cases for validate_password function.

The implementation under test is expected to be located in
'implementation.py' in the same directory as this test file.
"""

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


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_shorter_than_minimum_length(self):
        password = "Short1!"  # less than 12 chars

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_characters_fails(self):
        password = "Aa1!aaaaaaa"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_characters_passes_length_check(self):
        password = "Aa1!aaaaaaaa"  # 12 characters, meets all complexity rules
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_characters_passes_length_check(self):
        # Build a 72-character password satisfying all complexity rules
        password = "A" + "a" * 69 + "1!"
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_longer_than_72_characters_fails(self):
        password = "A" + "a" * 70 + "1!"  # 73 characters
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_much_longer_than_maximum_fails(self):
        password = "Aa1!" + "a" * 100

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password character complexity requirements."""

    def test_missing_lowercase_character(self):
        password = "STRONGP@SSW0RD"  # no lowercase

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_character(self):
        password = "weakpassword1!"  # no uppercase

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_character(self):
        password = "NoDigitsOrPunct"  # no digit/punctuation

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_uppercase_and_digit_punctuation(self):
        password = "weakpassword"  # no upper, no digit/punct, but long enough

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_only_lowercase_letters(self):
        password = "onlylowercase"  # all lowercase, 13 chars

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_only_uppercase_letters(self):
        password = "ONLYUPPERCASE"  # all uppercase, 13 chars

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one upper case character" not in result["password"]

    def test_only_digits(self):
        password = "123456789012"  # all digits, 12 chars

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_character_satisfies_requirement(self, special_char):
        password = f"ValidPassword{special_char}"  # has upper, lower, punctuation

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_digit_satisfies_digit_or_punctuation_requirement(self):
        password = "ValidPassword1"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios producing multiple simultaneous errors."""

    def test_too_short_and_missing_uppercase(self):
        password = "short1!"  # too short, no uppercase

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_too_short_missing_upper_and_digit(self):
        password = "short"  # too short, no upper, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_all_errors_except_blank(self):
        password = "aaaaaaaaaaa"  # 11 lowercase chars: too short, no upper, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "should be at least 12 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_passes(self):
        password = "StrongP@ssw0rd!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_is_not_modified(self):
        password = "AnotherValid1!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert isinstance(result["password"], str)

    def test_valid_password_with_multiple_special_characters(self):
        password = "C0mplex!ty@Pass#"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_minimum_valid_password(self):
        password = "Aa1!aaaaaaaa"  # exactly 12 chars, meets all rules

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnStructure:
    """Tests verifying the overall structure of returned tuples."""

    def test_error_result_is_tuple_of_length_two(self):
        result = validate_password(None)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_ok_result_is_tuple_of_length_two(self):
        result = validate_password("ValidPassword1!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_map_has_password_key_with_list_value(self):
        _, error_map = validate_password("short")

        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert all(isinstance(msg, str) for msg in error_map["password"])

    def test_ok_map_has_password_key_with_string_value(self):
        password = "ValidPassword1!"
        _, ok_map = validate_password(password)

        assert "password" in ok_map
        assert isinstance(ok_map["password"], str)
        assert ok_map["password"] == password


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_only_special_characters_and_length(self):
        password = "!?@#$%^&*_12"  # 12 chars, no letters at all

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"  # contains unicode but also valid ASCII chars

        status, result = validate_password(password)

        # Should still validate based on regex matching ASCII character classes
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_whitespace_only_is_not_blank_but_may_fail_complexity(self):
        password = " " * 12  # 12 spaces, not None/empty but fails complexity

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_leading_trailing_spaces_still_validated(self):
        password = "  StrongP@ss1  "  # padded with spaces, length 15

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_very_long_valid_password_at_boundary(self):
        password = "Aa1!" + "b" * 68  # 72 chars total
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}
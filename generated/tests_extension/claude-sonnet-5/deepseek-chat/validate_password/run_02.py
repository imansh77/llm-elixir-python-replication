"""
Comprehensive pytest test suite for validate_password function.

Tests cover:
- Valid/strong passwords
- Missing/None password
- Length validation (too short, too long, boundaries)
- Character complexity validation (lowercase, uppercase, digit/punctuation)
- Multiple simultaneous errors
- Edge cases and type handling
"""

import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation scenarios."""

    def test_strong_password_returns_ok(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_password_unmodified_on_success(self):
        password = "AnotherGood1@Pass"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_minimum_length_valid_password(self):
        # exactly 12 characters, meets all complexity rules
        password = "Abcdefg1@xyz"
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_valid_password(self):
        # exactly 72 characters, meets all complexity rules
        password = "A1@" + "a" * 69
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_multiple_special_characters(self):
        password = "Str0ng!P@ssword#123"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit_only_complexity(self):
        password = "abcdefgHIJK1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_only_complexity(self):
        password = "abcdefgHIJK!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})


class TestValidatePasswordMissing:
    """Tests for missing or None password."""

    def test_none_password_returns_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_status(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_none_password_error_message_content(self):
        _, error_map = validate_password(None)
        assert "can't be blank" in error_map["password"]


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_too_short_password(self):
        status, error_map = validate_password("Short1@")
        assert status == "error"
        assert any("12 character" in msg for msg in error_map["password"])

    def test_too_short_password_by_one_character(self):
        # 11 characters, should fail length check
        password = "Abcdefg1@xy"
        assert len(password) == 11
        status, error_map = validate_password(password)
        assert status == "error"
        assert any("12 character" in msg for msg in error_map["password"])

    def test_too_long_password(self):
        password = "A1@" + "a" * 100
        status, error_map = validate_password(password)
        assert status == "error"
        assert any("72 character" in msg for msg in error_map["password"])

    def test_too_long_password_by_one_character(self):
        # 73 characters, should fail length check
        password = "A1@" + "a" * 70
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert any("72 character" in msg for msg in error_map["password"])

    def test_empty_string_password(self):
        status, error_map = validate_password("")
        assert status == "error"
        assert len(error_map["password"]) > 0

    def test_empty_string_has_multiple_errors(self):
        # empty string fails length AND all complexity checks
        status, error_map = validate_password("")
        assert status == "error"
        assert len(error_map["password"]) == 4


class TestValidatePasswordComplexity:
    """Tests for password character complexity constraints."""

    def test_missing_lowercase_character(self):
        password = "ALLUPPERCASE1@"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]

    def test_missing_uppercase_character(self):
        password = "alllowercase1@"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]

    def test_missing_digit_or_punctuation(self):
        password = "NoDigitsOrPuncHere"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_weak_password_missing_upper_and_digit(self):
        result = validate_password("weakpassword")
        assert result == (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )

    def test_only_lowercase_letters(self):
        password = "onlylowercaseletters"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]
        assert "at least one lower case character" not in error_map["password"]

    def test_only_uppercase_letters(self):
        password = "ONLYUPPERCASELETTERS"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]
        assert "at least one upper case character" not in error_map["password"]

    def test_only_digits(self):
        password = "123456789012"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" not in error_map["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_short_and_no_uppercase(self):
        password = "short1@"
        status, error_map = validate_password(password)
        assert status == "error"
        assert any("12 character" in msg for msg in error_map["password"])
        assert "at least one upper case character" in error_map["password"]

    def test_all_errors_simultaneously(self):
        password = "aaaaa"  # too short, no upper, no digit/punct
        status, error_map = validate_password(password)
        assert status == "error"
        assert len(error_map["password"]) == 3
        assert any("12 character" in msg for msg in error_map["password"])
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_error_map_structure(self):
        status, error_map = validate_password("weak")
        assert isinstance(error_map, dict)
        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert all(isinstance(msg, str) for msg in error_map["password"])


class TestValidatePasswordTypeHandling:
    """Tests for handling of non-string, non-None inputs."""

    def test_integer_password_returns_error(self):
        status, error_map = validate_password(12345678901234)
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_list_password_returns_error(self):
        status, error_map = validate_password(["not", "a", "string"])
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_dict_password_returns_error(self):
        status, error_map = validate_password({"password": "value"})
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_float_password_returns_error(self):
        status, error_map = validate_password(123.456)
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_boolean_password_returns_error(self):
        status, error_map = validate_password(True)
        assert status == "error"
        assert "must be a string" in error_map["password"]


class TestValidatePasswordReturnType:
    """Tests to ensure the return type contract is respected."""

    def test_return_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_failure_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_success_data_is_dict_with_password_key(self):
        _, data = validate_password("StrongP@ssw0rd!")
        assert isinstance(data, dict)
        assert "password" in data
        assert data["password"] == "StrongP@ssw0rd!"

    def test_failure_data_is_dict_with_password_key(self):
        _, data = validate_password(None)
        assert isinstance(data, dict)
        assert "password" in data
        assert isinstance(data["password"], list)


class TestValidatePasswordSpecialCharacters:
    """Tests focused on the specific allowed punctuation/digit set."""

    @pytest.mark.parametrize(
        "special_char",
        ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"] + [str(d) for d in range(10)],
    )
    def test_each_allowed_special_character_satisfies_complexity(self, special_char):
        password = f"Abcdefghijk{special_char}"
        # Ensure length constraint met
        assert len(password) >= 12
        status, error_map = validate_password(password)
        assert status == "ok"

    def test_unallowed_punctuation_does_not_satisfy_digit_punct_rule(self):
        # '.' is not in the allowed punctuation set
        password = "Abcdefghijkl."
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]


class TestValidatePasswordExampleCalls:
    """Tests directly derived from the specification's example calls."""

    def test_example_missing_password(self):
        assert validate_password(None) == ("error", {"password": ["can't be blank"]})

    def test_example_weak_password(self):
        result = validate_password("weakpassword")
        expected = (
            "error",
            {
                "password": [
                    "at least one upper case character",
                    "at least one digit or punctuation character",
                ]
            },
        )
        assert result == expected

    def test_example_strong_password(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})
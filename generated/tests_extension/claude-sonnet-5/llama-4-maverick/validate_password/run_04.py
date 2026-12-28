import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation scenarios."""

    def test_strong_password_returns_ok(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_minimum_length_valid_password(self):
        password = "Abcdefg1!@#$"  # exactly 12 chars
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_valid_password(self):
        password = "Aa1!" + "a" * 68  # 72 chars total
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit_only_complexity(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_only_complexity(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_special_characters(self):
        password = "Abcdefghij!?@#$%^&*_0"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_success_does_not_modify_password(self):
        password = "StrongP@ssw0rd!"
        status, data = validate_password(password)
        assert data["password"] == password
        assert data["password"] is password


class TestValidatePasswordMissing:
    """Tests for missing or None password."""

    def test_none_password_returns_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_map_structure(self):
        status, error_map = validate_password(None)
        assert status == "error"
        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert "can't be blank" in error_map["password"]


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_too_short_password(self):
        result = validate_password("Short1!")
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_exactly_11_characters_fails(self):
        password = "Abcdefg1!@#"  # 11 chars
        assert len(password) == 11
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]

    def test_too_long_password(self):
        password = "Aa1!" + "a" * 69  # 73 chars
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in error_map["password"]

    def test_exactly_73_characters_fails(self):
        password = "Aa1!" + "b" * 69
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in error_map["password"]

    def test_empty_string_password(self):
        status, error_map = validate_password("")
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase(self):
        password = "PASSWORD123!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]

    def test_missing_uppercase(self):
        password = "password123!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]

    def test_missing_digit_or_punctuation(self):
        password = "PasswordOnly"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_weak_password_multiple_errors(self):
        result = validate_password("weakpassword")
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_only_lowercase_letters(self):
        password = "onlylowercase"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_only_uppercase_letters(self):
        password = "ONLYUPPERCASE"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_only_digits(self):
        password = "123456789012"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]

    def test_only_punctuation(self):
        password = "!@#$%^&*!@#$"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]


class TestValidatePasswordCombinedErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_short_and_missing_uppercase(self):
        password = "short1!"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors

    def test_short_and_missing_all_complexity(self):
        password = "short"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_errors_together(self):
        password = "aaaaa"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert len(errors) == 3
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_long_and_missing_lowercase(self):
        password = "A" * 73 + "1"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one lower case character" in errors


class TestValidatePasswordTypeHandling:
    """Tests for non-string, non-None inputs."""

    def test_integer_password(self):
        status, error_map = validate_password(12345678901234)
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_list_password(self):
        status, error_map = validate_password(["password"])
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_dict_password(self):
        status, error_map = validate_password({"password": "test"})
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_boolean_password(self):
        status, error_map = validate_password(True)
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_float_password(self):
        status, error_map = validate_password(123.456)
        assert status == "error"
        assert "must be a string" in error_map["password"]


class TestValidatePasswordReturnStructure:
    """Tests verifying the general structure of the returned tuple."""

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

    def test_success_data_is_dict(self):
        _, data = validate_password("StrongP@ssw0rd!")
        assert isinstance(data, dict)
        assert "password" in data

    def test_error_data_is_dict(self):
        _, error_map = validate_password(None)
        assert isinstance(error_map, dict)
        assert "password" in error_map
        assert isinstance(error_map["password"], list)

    def test_error_messages_are_strings(self):
        _, error_map = validate_password("weak")
        for message in error_map["password"]:
            assert isinstance(message, str)


class TestValidatePasswordExampleCalls:
    """Tests based directly on the specification's example calls."""

    def test_example_missing_password(self):
        assert validate_password(None) == ("error", {"password": ["can't be blank"]})

    def test_example_weak_password(self):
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

    def test_example_strong_password(self):
        assert validate_password("StrongP@ssw0rd!") == (
            "ok",
            {"password": "StrongP@ssw0rd!"},
        )
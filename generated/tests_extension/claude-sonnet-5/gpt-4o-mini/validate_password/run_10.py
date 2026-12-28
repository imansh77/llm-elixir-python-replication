"""
Comprehensive pytest test cases for validate_password function.
"""
import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_map_has_password_key(self):
        _, result = validate_password(None)

        assert "password" in result
        assert isinstance(result["password"], list)


class TestValidatePasswordTypeValidation:
    """Tests for non-string password inputs."""

    @pytest.mark.parametrize("bad_value", [123, 12.5, [], {}, True, False, ("tuple",)])
    def test_non_string_password_returns_error(self, bad_value):
        status, result = validate_password(bad_value)

        assert status == "error"
        assert "password" in result
        assert "must be a string" in result["password"]


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails_length(self):
        password = "Aa1!aaaaaaa"
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length(self):
        password = "Aa1!aaaaaaaa"
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_exactly_72_chars_passes_length(self):
        password = "Aa1!" + "a" * 68
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_73_chars_fails_length(self):
        password = "Aa1!" + "a" * 69
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_far_too_long_fails_length(self):
        password = "Aa1!" + "a" * 200

        status, result = validate_password(password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password_fails_multiple_checks(self):
        status, result = validate_password("")

        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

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

    def test_missing_uppercase_and_digit_returns_both_errors(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 2

    def test_digit_satisfies_complexity_requirement(self):
        status, result = validate_password("Strongpassword1")

        assert status == "ok"

    def test_punctuation_satisfies_complexity_requirement(self):
        status, result = validate_password("Strongpassword!")

        assert status == "ok"

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_character_satisfies_requirement(self, special_char):
        password = f"Strongpassword{special_char}"
        # ensure length constraint satisfied
        if len(password) < 12:
            password += "a" * (12 - len(password))

        status, result = validate_password(password)

        assert status == "ok"

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_each_digit_satisfies_requirement(self, digit):
        password = f"Strongpassword{digit}"

        status, result = validate_password(password)

        assert status == "ok"


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_valid_password_unmodified(self):
        password = "AnotherValid1@Password"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password

    def test_minimum_valid_password(self):
        password = "Aa1!aaaaaaaa"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "Aa1!" + "b" * 68

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests to verify multiple simultaneous validation failures."""

    def test_short_weak_password_returns_multiple_errors(self):
        status, result = validate_password("weak")

        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_uppercase_short_password_multiple_errors(self):
        status, result = validate_password("SHORT")

        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_error_message_order_matches_spec(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordReturnStructure:
    """Tests to confirm consistent output structure."""

    def test_success_returns_tuple_of_length_two(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple_of_length_two(self):
        result = validate_password(None)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)

        assert status == "error"

    def test_success_payload_is_dict_with_password_key(self):
        _, payload = validate_password("StrongP@ssw0rd!")

        assert isinstance(payload, dict)
        assert "password" in payload
        assert isinstance(payload["password"], str)

    def test_error_payload_is_dict_with_list_values(self):
        _, payload = validate_password(None)

        assert isinstance(payload, dict)
        for value in payload.values():
            assert isinstance(value, list)
            assert all(isinstance(item, str) for item in value)
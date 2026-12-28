import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_map_has_password_key_only(self):
        status, result = validate_password(None)
        assert status == "error"
        assert list(result.keys()) == ["password"]


class TestValidatePasswordTypeValidation:
    """Tests for non-string password inputs."""

    def test_integer_password_returns_error(self):
        status, result = validate_password(12345678901234)
        assert status == "error"
        assert result == {"password": ["must be a string"]}

    def test_list_password_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])
        assert status == "error"
        assert result == {"password": ["must be a string"]}

    def test_dict_password_returns_error(self):
        status, result = validate_password({"password": "StrongP@ssw0rd!"})
        assert status == "error"
        assert result == {"password": ["must be a string"]}

    def test_float_password_returns_error(self):
        status, result = validate_password(123.456)
        assert status == "error"
        assert result == {"password": ["must be a string"]}

    def test_boolean_password_returns_error(self):
        status, result = validate_password(True)
        assert status == "error"
        assert result == {"password": ["must be a string"]}


class TestValidatePasswordLength:
    """Tests for password length constraints (12-72 chars)."""

    def test_password_too_short_returns_error(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!aaaaaaa"
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!aaaaaaaa"
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" + "a" * 68
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_73_chars_fails(self):
        password = "Aa1!" + "a" * 69
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_way_too_long_returns_error(self):
        password = "Aa1!" + "a" * 200
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password_returns_multiple_errors(self):
        status, result = validate_password("")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

    def test_password_missing_lowercase(self):
        status, result = validate_password("STRONGP@SSW0RD!")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_password_missing_uppercase(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_password_missing_digit_or_punctuation(self):
        status, result = validate_password("WeakPasswordNoDigits")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_digit_satisfies_complexity(self):
        status, result = validate_password("Password1234")
        assert status == "ok"

    def test_password_with_punctuation_satisfies_complexity(self):
        status, result = validate_password("Password!@#$")
        assert status == "ok"

    def test_password_missing_uppercase_and_digit(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_password_only_lowercase(self):
        status, result = validate_password("onlylowercase")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_only_uppercase(self):
        status, result = validate_password("ONLYUPPERCASE")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_only_digits(self):
        status, result = validate_password("123456789012")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_password_all_special_characters_only(self):
        status, result = validate_password("!@#$%^&*()_+")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]


class TestValidatePasswordSpecialCharacters:
    """Tests to verify each allowed special/punctuation character."""

    @pytest.mark.parametrize("special_char", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_special_character_satisfies_requirement(self, special_char):
        password = f"Password{special_char}word"
        status, result = validate_password(password)
        assert status == "ok"

    @pytest.mark.parametrize("digit", ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"])
    def test_each_digit_satisfies_requirement(self, digit):
        password = f"Password{digit}word"
        status, result = validate_password(password)
        assert status == "ok"

    def test_disallowed_special_character_does_not_satisfy_requirement(self):
        # '-' is not in the allowed special character set
        password = "Password-word"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_valid_password_unmodified(self):
        password = "ValidPass123!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password

    def test_minimum_valid_password(self):
        password = "Abcdefghij1!"
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "Ab1!" + "x" * 68
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_all_character_types(self):
        password = "Aa1!Bb2@Cc3#"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters_still_valid_if_requirements_met(self):
        password = "Pässwörd123!"
        status, result = validate_password(password)
        assert status == "ok"


class TestValidatePasswordMultipleErrors:
    """Tests validating combined error scenarios."""

    def test_weak_password_multiple_errors(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert result == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_short_and_weak_password_multiple_errors(self):
        status, result = validate_password("weak")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 3

    def test_all_complexity_errors_at_once(self):
        password = "aaaaaaaaaaaa"  # only lowercase, 12 chars
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors
        assert "should be between 12 and 72 character(s)" not in errors


class TestValidatePasswordReturnType:
    """Tests to ensure return type structure correctness."""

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

    def test_error_data_is_dict_with_list_values(self):
        _, data = validate_password(None)
        assert isinstance(data, dict)
        assert isinstance(data["password"], list)
        assert all(isinstance(msg, str) for msg in data["password"])
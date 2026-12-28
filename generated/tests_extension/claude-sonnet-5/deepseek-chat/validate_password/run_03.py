import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password values."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_has_single_error(self):
        _, result = validate_password(None)
        assert len(result["password"]) == 1


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!" + "x" * 7  # 11 characters
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length(self):
        password = "Aa1!" + "x" * 8  # 12 characters
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_exactly_72_chars_passes_length(self):
        password = "Aa1!" + "x" * 68  # 72 characters
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_73_chars_fails(self):
        password = "Aa1!" + "x" * 69  # 73 characters
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_very_long_fails(self):
        password = "Aa1!" + "x" * 200
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_empty_string_password_fails_length_and_complexity(self):
        status, result = validate_password("")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase(self):
        status, result = validate_password("STRONGP@SSW0RD!")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase(self):
        status, result = validate_password("strongp@ssw0rd!")
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation(self):
        status, result = validate_password("StrongPasswordOnly")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_no_upper_no_digit(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_only_digits_fails_lower_and_upper(self):
        status, result = validate_password("123456789012")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]

    def test_only_uppercase_letters(self):
        status, result = validate_password("ABCDEFGHIJKL")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_lowercase_letters(self):
        status, result = validate_password("abcdefghijkl")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_punctuation_satisfies_digit_or_punct_requirement(self):
        status, result = validate_password("Password!World")
        assert status == "ok"

    def test_digit_satisfies_digit_or_punct_requirement(self):
        status, result = validate_password("Password1World")
        assert status == "ok"

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_each_allowed_special_char_satisfies_requirement(self, special_char):
        password = f"Password{special_char}World"
        status, result = validate_password(password)
        assert status == "ok"

    def test_disallowed_special_char_does_not_satisfy_requirement(self):
        # '(' is not in the allowed set of punctuation
        status, result = validate_password("PasswordWorld(")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for valid passwords."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_password_unmodified_on_success(self):
        password = "AnotherStrong1!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password

    def test_minimum_valid_password(self):
        password = "Aa1!aaaaaaaa"  # 12 chars, meets all requirements
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_all_character_types(self):
        password = "Complex1Pass!"
        status, result = validate_password(password)
        assert status == "ok"


class TestValidatePasswordMultipleErrors:
    """Tests for cases with multiple simultaneous validation failures."""

    def test_short_and_missing_upper(self):
        status, result = validate_password("short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_short_and_missing_digit_and_upper(self):
        status, result = validate_password("short")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_all_errors_at_once(self):
        status, result = validate_password("1")
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_error_order_matches_specification(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordReturnType:
    """Tests to verify the shape and type of the return values."""

    def test_returns_tuple(self):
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
        assert isinstance(data["password"], str)

    def test_error_data_is_dict_with_list_values(self):
        _, data = validate_password(None)
        assert isinstance(data, dict)
        assert "password" in data
        assert isinstance(data["password"], list)
        assert all(isinstance(msg, str) for msg in data["password"])
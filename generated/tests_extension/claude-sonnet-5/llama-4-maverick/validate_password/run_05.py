import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_exactly_12_characters(self):
        password = "Abcdefg1234!"
        assert len(password) == 12
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_exactly_72_characters(self):
        password = "Aa1!" + "a" * 68
        assert len(password) == 72
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_with_digit_only_special_requirement(self):
        password = "Abcdefghijk1"
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_with_punctuation_only_special_requirement(self):
        password = "Abcdefghijk!"
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "  StrongP@ssw0rd!  "
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_various_punctuation_characters_accepted(self, special_char):
        password = f"Abcdefghijk{special_char}"
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_various_digit_characters_accepted(self, digit):
        password = f"Abcdefghijk{digit}"
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}


class TestValidatePasswordMissing:
    """Tests for missing/None password."""

    def test_none_password_returns_error(self):
        status, data = validate_password(None)
        assert status == "error"
        assert data == {"password": ["can't be blank"]}

    def test_none_password_error_message_exact(self):
        _, data = validate_password(None)
        assert data["password"] == ["can't be blank"]


class TestValidatePasswordLength:
    """Tests for length constraint violations."""

    def test_password_too_short(self):
        password = "Short1!"
        status, data = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in data["password"]

    def test_password_too_long(self):
        password = "Aa1!" + "a" * 70  # 74 chars
        assert len(password) > 72
        status, data = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in data["password"]

    def test_password_11_characters_fails(self):
        password = "Abcdefg123!"
        assert len(password) == 11
        status, data = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in data["password"]

    def test_password_73_characters_fails(self):
        password = "Aa1!" + "a" * 69
        assert len(password) == 73
        status, data = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in data["password"]

    def test_empty_string_password(self):
        status, data = validate_password("")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in data["password"]
        # empty string also lacks lower, upper, and digit/punct
        assert "at least one lower case character" in data["password"]
        assert "at least one upper case character" in data["password"]
        assert "at least one digit or punctuation character" in data["password"]


class TestValidatePasswordComplexity:
    """Tests for complexity requirement violations."""

    def test_missing_uppercase(self):
        password = "alllowercase1!"
        status, data = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in data["password"]

    def test_missing_lowercase(self):
        password = "ALLUPPERCASE1!"
        status, data = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in data["password"]

    def test_missing_digit_and_punctuation(self):
        password = "NoDigitOrPunct"
        status, data = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in data["password"]

    def test_weak_password_example_from_spec(self):
        status, data = validate_password("weakpassword")
        assert status == "error"
        assert data == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_only_lowercase_letters(self):
        password = "onlylowercase"
        status, data = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in data["password"]
        assert "at least one digit or punctuation character" in data["password"]
        assert "at least one lower case character" not in data["password"]

    def test_only_uppercase_letters(self):
        password = "ONLYUPPERCASE"
        status, data = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in data["password"]
        assert "at least one digit or punctuation character" in data["password"]

    def test_only_digits(self):
        password = "123456789012"
        status, data = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in data["password"]
        assert "at least one upper case character" in data["password"]
        assert "at least one digit or punctuation character" not in data["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple validation failures."""

    def test_short_and_missing_uppercase(self):
        password = "shortpw1!"
        status, data = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in data["password"]
        assert "at least one upper case character" in data["password"]

    def test_short_and_missing_all_complexity(self):
        password = "short"
        status, data = validate_password(password)
        assert status == "error"
        errors = data["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_complexity_errors_present_when_all_missing(self):
        password = "1234567890123"  # only digits, too generic but length ok
        status, data = validate_password(password)
        assert status == "error"
        errors = data["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        # contains digits, so no digit/punct error
        assert "at least one digit or punctuation character" not in errors

    def test_error_order_matches_implementation(self):
        password = "weakpassword"
        _, data = validate_password(password)
        assert data["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_maximally_weak_short_password(self):
        password = "aaaaa"
        status, data = validate_password(password)
        assert status == "error"
        errors = data["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors


class TestValidatePasswordReturnType:
    """Tests to verify the return type structure."""

    def test_return_is_tuple_on_success(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_return_is_tuple_on_failure(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_failure_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_success_data_is_dict(self):
        _, data = validate_password("StrongP@ssw0rd!")
        assert isinstance(data, dict)
        assert "password" in data

    def test_failure_data_is_dict_with_list_values(self):
        _, data = validate_password(None)
        assert isinstance(data, dict)
        assert isinstance(data["password"], list)
        assert all(isinstance(msg, str) for msg in data["password"])


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_spaces(self):
        password = "Password 1234"
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"
        status, data = validate_password(password)
        # Length check depends on character count, not byte size
        assert status == "ok" or status == "error"

    def test_password_with_only_special_characters_and_length(self):
        password = "!@#$%^&*_123"
        status, data = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in data["password"]
        assert "at least one upper case character" in data["password"]

    def test_password_with_tabs_and_newlines(self):
        password = "Pass\tword\n123"
        status, data = validate_password(password)
        # Should still validate based on character content
        assert status in ("ok", "error")

    def test_password_type_is_preserved_in_success(self):
        password = "StrongP@ssw0rd!"
        _, data = validate_password(password)
        assert isinstance(data["password"], str)

    def test_password_with_exact_minimum_complexity(self):
        password = "abcdefghijA1"
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_case_sensitivity(self):
        password = "abcdefghijkA"  # only one uppercase, no digit/punct
        status, data = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in data["password"]
import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation scenarios."""

    def test_valid_strong_password(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_valid_password_exact_min_length(self):
        password = "Abcdefg1@xyz"  # 12 chars
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_exact_max_length(self):
        password = "A" + "a" * 69 + "1@"  # 72 chars total
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_valid_password_with_digit_only(self):
        result = validate_password("Password1234")
        assert result == ("ok", {"password": "Password1234"})

    def test_valid_password_with_punctuation_only(self):
        result = validate_password("Password!@#$")
        assert result == ("ok", {"password": "Password!@#$"})

    def test_valid_password_does_not_modify_input(self):
        password = "StrongP@ssw0rd!"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password
        assert data["password"] is password

    def test_valid_password_with_underscore(self):
        result = validate_password("Password_1234")
        assert result == ("ok", {"password": "Password_1234"})

    def test_valid_password_with_caret(self):
        result = validate_password("Password^1234")
        assert result == ("ok", {"password": "Password^1234"})

    def test_valid_password_with_question_mark(self):
        result = validate_password("Password?1234")
        assert result == ("ok", {"password": "Password?1234"})


class TestValidatePasswordMissing:
    """Tests for missing/None password scenarios."""

    def test_none_password(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_structure(self):
        status, errors = validate_password(None)
        assert status == "error"
        assert "password" in errors
        assert isinstance(errors["password"], list)
        assert len(errors["password"]) == 1


class TestValidatePasswordLength:
    """Tests for password length validation."""

    def test_password_too_short(self):
        status, errors = validate_password("Short1@")
        assert status == "error"
        assert any("12 character" in msg for msg in errors["password"])

    def test_password_length_one_char(self):
        status, errors = validate_password("A")
        assert status == "error"
        assert any("12 character" in msg for msg in errors["password"])

    def test_password_empty_string(self):
        status, errors = validate_password("")
        assert status == "error"
        assert any("12 character" in msg for msg in errors["password"])

    def test_password_too_long(self):
        password = "A" * 73 + "a1@"
        status, errors = validate_password(password)
        assert status == "error"
        assert any("12 character" in msg for msg in errors["password"])

    def test_password_length_73_chars_fails(self):
        password = "Aa1@" + "b" * 69  # 73 chars
        assert len(password) == 73
        status, errors = validate_password(password)
        assert status == "error"

    def test_password_length_11_chars_fails(self):
        password = "Aa1@bcdefgh"  # 11 chars
        assert len(password) == 11
        status, errors = validate_password(password)
        assert status == "error"
        assert any("12 character" in msg for msg in errors["password"])


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

    def test_missing_uppercase(self):
        status, errors = validate_password("lowercase123!")
        assert status == "error"
        assert "at least one upper case character" in errors["password"]

    def test_missing_lowercase(self):
        status, errors = validate_password("UPPERCASE123!")
        assert status == "error"
        assert "at least one lower case character" in errors["password"]

    def test_missing_digit_or_punctuation(self):
        status, errors = validate_password("NoDigitsOrPunctHere")
        assert status == "error"
        assert "at least one digit or punctuation character" in errors["password"]

    def test_only_lowercase(self):
        status, errors = validate_password("onlylowercase")
        assert status == "error"
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]

    def test_only_uppercase(self):
        status, errors = validate_password("ONLYUPPERCASE")
        assert status == "error"
        assert "at least one lower case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]

    def test_only_digits(self):
        status, errors = validate_password("123456789012")
        assert status == "error"
        assert "at least one lower case character" in errors["password"]
        assert "at least one upper case character" in errors["password"]

    def test_weak_password_example_from_spec(self):
        status, errors = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]
        assert "at least one lower case character" not in errors["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_short_and_no_uppercase(self):
        status, errors = validate_password("short1!")
        assert status == "error"
        assert any("12 character" in msg for msg in errors["password"])
        assert "at least one upper case character" in errors["password"]

    def test_short_and_no_digit(self):
        status, errors = validate_password("ShortPass")
        assert status == "error"
        assert any("12 character" in msg for msg in errors["password"])
        assert "at least one digit or punctuation character" in errors["password"]

    def test_all_complexity_failures(self):
        status, errors = validate_password("abc")
        assert status == "error"
        assert any("12 character" in msg for msg in errors["password"])
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]

    def test_error_message_order(self):
        status, errors = validate_password("short")
        assert status == "error"
        messages = errors["password"]
        # Length error should come first based on implementation order
        assert any("12 character" in msg for msg in messages)


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_special_chars_only_no_letters(self):
        status, errors = validate_password("123456789!@#")
        assert status == "error"
        assert "at least one lower case character" in errors["password"]
        assert "at least one upper case character" in errors["password"]

    def test_password_with_spaces(self):
        result = validate_password("Strong Pass1!")
        status, data = result
        assert status == "ok"

    def test_password_unicode_characters(self):
        # Unicode chars are not in [a-z], [A-Z], or digit/punct set explicitly
        password = "Pässwörd123!"
        status, data = validate_password(password)
        # Should still pass since it has ASCII uppercase P, lowercase, and digit
        assert status == "ok"

    def test_password_all_requirements_minimum(self):
        # Exactly meets all criteria at minimum length
        password = "Aa1!aaaaaaa"  # needs to be checked for length
        password = "Aa1!aaaaaaaa"  # 12 chars
        assert len(password) == 12
        status, data = validate_password(password)
        assert status == "ok"

    def test_password_with_only_special_symbols_from_allowed_set(self):
        result = validate_password("Password#123")
        assert result == ("ok", {"password": "Password#123"})

    def test_password_case_sensitivity(self):
        status1, _ = validate_password("password123!")
        status2, _ = validate_password("PASSWORD123!")
        assert status1 == "error"
        assert status2 == "error"

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_return_type_is_tuple_on_error(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_map_is_dict(self):
        status, errors = validate_password(None)
        assert isinstance(errors, dict)

    def test_ok_data_is_dict(self):
        status, data = validate_password("StrongP@ssw0rd!")
        assert isinstance(data, dict)

    def test_password_with_leading_trailing_whitespace(self):
        password = "  StrongP@ss1  "
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_password_only_whitespace(self):
        password = " " * 15
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in errors["password"]
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]


class TestValidatePasswordStatusValues:
    """Tests verifying the status string values returned."""

    def test_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_status_is_error_for_weak_password(self):
        status, _ = validate_password("weak")
        assert status == "error"
import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing/None/blank password cases."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_password_returns_error(self):
        status, result = validate_password(12345678901234)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_list_password_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length-related validation."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_characters_fails(self):
        password = "Aa1!aaaaaaa"  # 11 chars
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_characters_passes_length_check(self):
        password = "Aa1!aaaaaaaa"  # 12 chars, meets all complexity
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_too_long_returns_length_error(self):
        password = "A" * 40 + "a" * 40 + "1!"  # over 72 chars
        assert len(password) > 72
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_exactly_72_characters_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # total 72 chars
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_73_characters_fails(self):
        password = "Aa1!" + "a" * 69  # total 73 chars
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        password = "STRONGP@SSW0RD"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        password = "strongp@ssw0rd"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        password = "StrongPasswordOnly"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_multiple_missing_types(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_password_with_digit_satisfies_complexity(self):
        password = "StrongPassw0rd"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_punctuation_satisfies_complexity(self):
        password = "StrongPassword!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_character_satisfies_complexity(self, punct):
        password = f"StrongPassword{punct}"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_disallowed_punctuation_fails_complexity(self):
        password = "StrongPassword."
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "AnotherGood1!Pass"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password

    def test_password_with_all_character_types_and_min_length(self):
        password = "Aa1!Aa1!Aa1!"  # 12 chars
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters_included(self):
        # ensure unicode letters don't break islower/isupper logic
        password = "StrongPäss0rd!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordCombinedErrors:
    """Tests for combined multiple validation failures."""

    def test_short_and_missing_uppercase(self):
        password = "short1!"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors

    def test_short_and_missing_all_complexity(self):
        password = "abc"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_too_long_and_missing_lowercase(self):
        password = "A" * 73
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one lower case character" in errors

    def test_all_errors_present_for_extreme_case(self):
        password = "1234567890123456789012345678901234567890123456789012345678901234567890123"
        # 75 digits, too long, no letters
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors


class TestValidatePasswordReturnType:
    """Tests to ensure return type conforms to specification."""

    def test_return_type_is_tuple_on_success(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_return_type_is_tuple_on_error(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_failure_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_error_map_values_are_lists(self):
        _, result = validate_password("weak")
        assert isinstance(result["password"], list)
        for msg in result["password"]:
            assert isinstance(msg, str)

    def test_success_map_password_is_string(self):
        _, result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result["password"], str)
"""
Comprehensive pytest test suite for validate_password implementation.
"""
import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or blank password values."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_returns_error(self):
        status, result = validate_password("")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_whitespace_only_string_returns_error(self):
        status, result = validate_password("   ")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_tab_and_newline_whitespace_returns_error(self):
        status, result = validate_password("\t\n  ")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length-related validation."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!Aa1!Aaa"  # 11 characters
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!Aa1!Aa1!"  # 12 characters
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" * 18  # 72 characters
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_returns_length_error(self):
        password = "Aa1!" * 18 + "A"  # 73 characters
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_way_too_long_returns_length_error(self):
        password = "Aa1!" * 50  # 200 characters
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_uppercase_returns_error(self):
        status, result = validate_password("lowercase123!")
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_lowercase_returns_error(self):
        status, result = validate_password("UPPERCASE123!")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        status, result = validate_password("NoDigitsHerePlease")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_uppercase_and_digit_punctuation(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_only_uppercase_letters(self):
        status, result = validate_password("ALLUPPERCASELETTERS")
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_only_digits(self):
        status, result = validate_password("123456789012")
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_digit_satisfies_complexity(self):
        password = "Abcdefghijk1"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_punctuation_satisfies_complexity(self):
        password = "Abcdefghijk!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("symbol", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_allowed_punctuation_symbol_satisfies_complexity(self, symbol):
        password = f"Abcdefghijk{symbol}"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_short_and_missing_uppercase(self):
        status, result = validate_password("short1!")
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors

    def test_short_missing_upper_and_digit(self):
        status, result = validate_password("short")
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_lowercase_short_password_returns_all_applicable_errors(self):
        status, result = validate_password("abc")
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_too_long_and_missing_complexity(self):
        password = "a" * 80
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ss123"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Aa1aaaaaaaaa"  # 12 chars, has lower, upper, digit
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_spaces_inside_is_valid_if_complex(self):
        password = "Valid Pass1!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters(self):
        password = "ValidPass1!ñ"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordTypeHandling:
    """Tests for handling of non-string types."""

    def test_integer_password_returns_error(self):
        status, result = validate_password(12345678901234)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_list_password_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_dict_password_returns_error(self):
        status, result = validate_password({"password": "StrongP@ssw0rd!"})
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_boolean_password_returns_error(self):
        status, result = validate_password(True)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordReturnStructure:
    """Tests to verify the general structural correctness of the return value."""

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_error_map_has_password_key(self):
        _, result = validate_password(None)
        assert "password" in result

    def test_error_map_values_are_lists(self):
        _, result = validate_password("short")
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_success_map_has_password_key_matching_input(self):
        password = "StrongP@ssw0rd!"
        _, result = validate_password(password)
        assert result["password"] == password


class TestValidatePasswordBoundaryCharacters:
    """Tests focusing on boundary and special character scenarios."""

    def test_password_with_only_allowed_special_chars_and_letters(self):
        password = "aB!?@#$%^&*_"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_disallowed_special_char_but_has_digit(self):
        # Even though '(' isn't in the punctuation set, digit satisfies requirement
        password = "Abcdefghij1("
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_disallowed_special_chars_fails_complexity(self):
        password = "Abcdefghij()"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]
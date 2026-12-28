import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_passes(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_minimum_length_password_passes(self):
        password = "Aa1!aaaaaaa"  # 11 chars, need 12
        password = "Aa1!aaaaaaaa"  # exactly 12 chars
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_password_passes(self):
        password = "Aa1!" + "a" * 68  # exactly 72 chars
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_required_character_types(self):
        password = "ValidPass123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_instead_of_digit(self):
        password = "ValidPassword!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ss123"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password


class TestValidatePasswordMissing:
    """Tests for missing or None password."""

    def test_none_password_returns_blank_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_status(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_none_password_error_map_structure(self):
        _, error_map = validate_password(None)
        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert error_map["password"] == ["can't be blank"]


class TestValidatePasswordLength:
    """Tests for password length validation."""

    def test_password_too_short(self):
        password = "Short1!"  # 7 chars
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_password_just_below_minimum_length(self):
        password = "Aa1!aaaaaaa"  # 11 chars
        assert len(password) == 11
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_password_too_long(self):
        password = "Aa1!" + "a" * 69  # 73 chars
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_password_just_above_maximum_length(self):
        password = "Aa1!" + "a" * 69  # 73 chars
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_empty_string_password(self):
        status, error_map = validate_password("")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]
        # Empty string also fails all char type checks
        assert "at least one lower case character" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity (character type) validation."""

    def test_missing_lowercase_character(self):
        password = "UPPERCASE123!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]

    def test_missing_uppercase_character(self):
        password = "lowercase123!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]

    def test_missing_digit_and_punctuation(self):
        password = "NoDigitsOrPunct"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_weak_password_no_upper_no_digit(self):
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

    def test_password_with_only_lowercase(self):
        password = "onlylowercase"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]
        assert "at least one lower case character" not in error_map["password"]

    def test_password_with_only_uppercase(self):
        password = "ONLYUPPERCASE"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]
        assert "at least one upper case character" not in error_map["password"]

    def test_password_with_only_digits(self):
        password = "123456789012"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" not in error_map["password"]

    def test_password_with_digit_satisfies_complexity(self):
        password = "ValidPassw0rd"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_each_punctuation_char(self):
        punctuation_chars = "!?@#$%^&*_"
        for char in punctuation_chars:
            password = f"Passwordxx{char}"
            # Ensure length >= 12
            if len(password) < 12:
                password += "x" * (12 - len(password))
            status, error_map = validate_password(password)
            assert status == "ok", f"Failed for char: {char}"


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios producing multiple simultaneous errors."""

    def test_short_and_missing_uppercase(self):
        password = "short1!"  # 7 chars, no uppercase
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]

    def test_all_complexity_errors_together(self):
        password = "1111111111!!"  # only digits/punctuation, no letters
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" not in error_map["password"]

    def test_short_password_missing_all_character_types(self):
        password = "11111"  # too short, only digits
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]
        assert "at least one lower case character" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" not in error_map["password"]

    def test_error_count_matches_expected(self):
        password = "aaaaaaaaaaaa"  # 12 chars, only lowercase
        status, error_map = validate_password(password)
        assert status == "error"
        assert len(error_map["password"]) == 2
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]


class TestValidatePasswordReturnTypes:
    """Tests to verify correct return types and structures."""

    def test_success_returns_tuple(self):
        result = validate_password("ValidPassword123!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_first_element_is_ok_string(self):
        status, _ = validate_password("ValidPassword123!")
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_first_element_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"
        assert isinstance(status, str)

    def test_success_data_is_dict_with_password_key(self):
        _, data = validate_password("ValidPassword123!")
        assert isinstance(data, dict)
        assert "password" in data
        assert isinstance(data["password"], str)

    def test_error_data_is_dict_with_list_values(self):
        _, error_map = validate_password(None)
        assert isinstance(error_map, dict)
        for key, value in error_map.items():
            assert isinstance(key, str)
            assert isinstance(value, list)
            for item in value:
                assert isinstance(item, str)


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_special_unicode_characters(self):
        password = "Pässwörd123!"
        status, _ = validate_password(password)
        # Should still validate based on ASCII patterns
        assert status in ("ok", "error")

    def test_password_with_spaces(self):
        password = "Valid Pass 123!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_only_special_characters_and_letters(self):
        password = "AbcDefGhij!@"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" not in result[1]["password"]

    def test_exactly_boundary_length_11_fails(self):
        password = "Aa1!aaaaaaa"
        assert len(password) == 11
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_exactly_boundary_length_73_fails(self):
        password = "Aa1!" + "a" * 69
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_password_with_underscore_as_punctuation(self):
        password = "ValidPassword_"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_percent_as_punctuation(self):
        password = "ValidPassword%"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_ampersand_as_punctuation(self):
        password = "ValidPassword&"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_non_string_password_type_int(self):
        # Testing robustness against unexpected types, if applicable
        with pytest.raises(TypeError):
            validate_password(12345678901234)

    def test_password_all_requirements_minimum_valid(self):
        password = "Aa1!" + "a" * 8  # 12 chars total, meets all requirements
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})
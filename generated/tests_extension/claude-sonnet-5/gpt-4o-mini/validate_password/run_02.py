import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_returns_ok(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_minimum_length_password_valid(self):
        password = "Abcdefghij1!"  # exactly 12 characters
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_password_valid(self):
        # 72 characters, satisfying all complexity requirements
        password = "A" + "a" * 69 + "1!"
        assert len(password) == 72
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_with_all_required_char_types(self):
        password = "ValidPass123!"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_password_with_punctuation_only_special_char(self):
        password = "Passwordwith#"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_password_with_digit_only_special_char(self):
        password = "Passwordwith1"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ss1"
        status, data = validate_password(password)
        assert data["password"] is password or data["password"] == password


class TestValidatePasswordMissing:
    """Tests for missing/None password scenarios."""

    def test_none_password_returns_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_structure(self):
        status, errors = validate_password(None)
        assert status == "error"
        assert "password" in errors
        assert isinstance(errors["password"], list)
        assert errors["password"] == ["can't be blank"]


class TestValidatePasswordLength:
    """Tests for length validation."""

    def test_too_short_password(self):
        status, errors = validate_password("Short1!")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in errors["password"]

    def test_too_long_password(self):
        password = "A" + "a" * 71 + "1!"  # 74 chars, too long
        assert len(password) > 72
        status, errors = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in errors["password"]

    def test_empty_string_password(self):
        status, errors = validate_password("")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in errors["password"]
        assert "at least one lower case character" in errors["password"]
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]

    def test_length_exactly_11_chars_fails(self):
        password = "Abcdefghi1!"  # 11 characters
        assert len(password) == 11
        status, errors = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in errors["password"]

    def test_length_exactly_73_chars_fails(self):
        password = "A" + "a" * 70 + "1!"  # 73 chars
        assert len(password) == 73
        status, errors = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in errors["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity validation."""

    def test_missing_uppercase(self):
        password = "weakpassword1!"
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in errors["password"]

    def test_missing_lowercase(self):
        password = "WEAKPASSWORD1!"
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in errors["password"]

    def test_missing_digit_and_punctuation(self):
        password = "WeakPasswordOnly"
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in errors["password"]

    def test_missing_uppercase_and_digit_punctuation(self):
        password = "weakpassword"
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]
        assert len(errors["password"]) == 2

    def test_missing_lowercase_and_uppercase(self):
        password = "123456789012!"
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in errors["password"]
        assert "at least one upper case character" in errors["password"]

    def test_only_lowercase_letters(self):
        password = "onlylowercase"
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]

    def test_only_uppercase_letters(self):
        password = "ONLYUPPERCASE"
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]

    def test_only_digits(self):
        password = "123456789012"
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in errors["password"]
        assert "at least one upper case character" in errors["password"]


class TestValidatePasswordSpecialCharacters:
    """Tests for various special/punctuation characters accepted as complexity."""

    @pytest.mark.parametrize("special_char", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_allowed_special_character_satisfies_requirement(self, special_char):
        password = f"Passwordabc{special_char}"
        status, data_or_errors = validate_password(password)
        assert status == "ok"

    @pytest.mark.parametrize("digit", ["0", "1", "5", "9"])
    def test_each_digit_satisfies_requirement(self, digit):
        password = f"Passwordabc{digit}"
        status, data_or_errors = validate_password(password)
        assert status == "ok"


class TestValidatePasswordMultipleErrors:
    """Tests for combined validation failures."""

    def test_all_validations_fail(self):
        password = "short"
        status, errors = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in errors["password"]
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]

    def test_error_messages_order(self):
        password = "short"
        status, errors = validate_password(password)
        assert status == "error"
        # length check happens first, then case checks, then digit/punct check
        assert errors["password"][0] == "should be between 12 and 72 character(s)"

    def test_only_length_fails(self):
        password = "Abc123!"  # too short but has all char types
        status, errors = validate_password(password)
        assert status == "error"
        assert errors["password"] == ["should be between 12 and 72 character(s)"]

    def test_length_and_case_fail_together(self):
        password = "abc123!"  # too short, missing uppercase
        status, errors = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in errors["password"]
        assert "at least one upper case character" in errors["password"]


class TestValidatePasswordNonStringInput:
    """Tests for non-string, non-None inputs."""

    def test_integer_password_returns_error(self):
        status, errors = validate_password(12345678901234)
        assert status == "error"
        assert errors["password"] == ["must be a string"]

    def test_list_password_returns_error(self):
        status, errors = validate_password(["a", "b"])
        assert status == "error"
        assert errors["password"] == ["must be a string"]

    def test_dict_password_returns_error(self):
        status, errors = validate_password({"key": "value"})
        assert status == "error"
        assert errors["password"] == ["must be a string"]

    def test_boolean_password_returns_error(self):
        status, errors = validate_password(True)
        assert status == "error"
        assert errors["password"] == ["must be a string"]

    def test_float_password_returns_error(self):
        status, errors = validate_password(123.456)
        assert status == "error"
        assert errors["password"] == ["must be a string"]


class TestValidatePasswordReturnStructure:
    """Tests validating overall structure of return values."""

    def test_return_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_value(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_error_status_value(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_success_data_is_dict_with_password_key(self):
        _, data = validate_password("StrongP@ssw0rd!")
        assert isinstance(data, dict)
        assert "password" in data

    def test_error_data_is_dict_with_password_key(self):
        _, errors = validate_password(None)
        assert isinstance(errors, dict)
        assert "password" in errors
        assert isinstance(errors["password"], list)

    def test_error_list_contains_only_strings(self):
        _, errors = validate_password("short")
        for msg in errors["password"]:
            assert isinstance(msg, str)


class TestValidatePasswordEdgeCases:
    """Additional edge cases for thorough coverage."""

    def test_whitespace_only_password_too_short(self):
        password = "   "
        status, errors = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in errors["password"]

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"
        status, result = validate_password(password)
        # Should pass length/complexity if length >= 12 and has required chars
        if len(password) >= 12:
            assert status == "ok"
        else:
            assert status == "error"

    def test_password_with_spaces_but_valid_complexity(self):
        password = "Valid Pass 1!"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_password_exactly_meets_all_requirements_minimally(self):
        password = "Aa1!aaaaaaaa"  # 12 chars, has lower, upper, digit/punct
        assert len(password) == 12
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_very_long_valid_password_within_bounds(self):
        password = "A" * 30 + "a" * 30 + "1!" + "b" * 10  # 72 chars
        assert len(password) == 72
        status, data = validate_password(password)
        assert status == "ok"

    def test_password_missing_all_complexity_but_correct_length(self):
        password = "            "  # 12 spaces, no letters/digits/punct in allowed set
        status, errors = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in errors["password"]
        assert "at least one upper case character" in errors["password"]
        assert "at least one digit or punctuation character" in errors["password"]
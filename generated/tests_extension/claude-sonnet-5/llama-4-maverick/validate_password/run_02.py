import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_missing_password_defaults_to_none_behavior(self):
        # Simulate missing input by passing None explicitly
        status, result = validate_password(None)
        assert status == "error"
        assert "can't be blank" in result["password"]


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
    """Tests for password length constraints."""

    def test_password_too_short_returns_error(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!aaaaaaa"  # 11 chars
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!aaaaaaaa"  # 12 chars, meets all complexity too
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # total 72 chars
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length_check(self):
        password = "Aa1!" + "a" * 69  # total 73 chars
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_way_too_long_fails(self):
        password = "Aa1!" + "a" * 200
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_empty_string_password_fails_length_and_complexity(self):
        status, result = validate_password("")
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_uppercase_returns_error(self):
        status, result = validate_password("weakpassword1!")
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_lowercase_returns_error(self):
        status, result = validate_password("WEAKPASSWORD1!")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        status, result = validate_password("WeakPasswordOnly")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_no_uppercase_no_digit_or_punctuation(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_only_lowercase_letters(self):
        status, result = validate_password("onlylowercase")
        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_only_uppercase_letters(self):
        status, result = validate_password("ONLYUPPERCASE")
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
        status, result = validate_password("Password1234")
        assert status == "ok"
        assert result == {"password": "Password1234"}

    def test_punctuation_satisfies_complexity(self):
        status, result = validate_password("Password!@#$")
        assert status == "ok"
        assert result == {"password": "Password!@#$"}

    @pytest.mark.parametrize("special_char", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_allowed_special_char_satisfies_complexity(self, special_char):
        password = f"Password{special_char}abc"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_unsupported_special_char_does_not_satisfy_digit_punct_requirement(self):
        # '.' is not in the allowed punctuation set
        status, result = validate_password("Passwordabc.")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for scenarios producing multiple simultaneous errors."""

    def test_multiple_errors_reported_together(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert result == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_short_and_weak_password_returns_all_errors(self):
        status, result = validate_password("weak1")
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert len(errors) >= 2

    def test_all_complexity_errors_and_length_error(self):
        status, result = validate_password("short")
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors


class TestValidatePasswordSuccess:
    """Tests for successful password validation scenarios."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_password_unmodified_on_success(self):
        password = "AnotherStr0ngPass!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password(self):
        password = "Abcdefghij1!"  # 12 characters, all requirements met
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "A" + "a" * 69 + "1!"  # 72 chars total
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_all_character_types(self):
        password = "MixedCase123!@#"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters_still_valid_if_requirements_met(self):
        password = "StrongPäss1!ord"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnStructure:
    """Tests ensuring the correct structure and types are returned."""

    def test_success_returns_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_has_correct_key(self):
        _, result = validate_password(None)
        assert "password" in result
        assert isinstance(result["password"], list)

    def test_error_map_values_are_strings(self):
        _, result = validate_password("weak")
        for error in result["password"]:
            assert isinstance(error, str)

    def test_success_data_has_correct_key(self):
        _, result = validate_password("StrongP@ssw0rd!")
        assert "password" in result
        assert isinstance(result["password"], str)


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_only_whitespace(self):
        status, result = validate_password("            ")  # 12 spaces
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_leading_trailing_whitespace_counts_in_length(self):
        password = "  Aa1!aaaaa  "  # includes whitespace, 13 chars
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_with_newline_characters(self):
        password = "StrongP@ss\n0rd!"
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_all_special_characters_and_numbers_no_letters(self):
        status, result = validate_password("123456789!@#")
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_password_case_sensitivity_for_letters(self):
        status, result = validate_password("ABCDEFGHIJ12")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_repeated_calls_are_idempotent(self):
        password = "StrongP@ssw0rd!"
        result1 = validate_password(password)
        result2 = validate_password(password)
        assert result1 == result2

    def test_password_with_exactly_one_of_each_required_type(self):
        password = "aB1aaaaaaaaa"  # lower, upper, digit, length 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}
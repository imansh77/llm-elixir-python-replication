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

    @pytest.mark.parametrize("invalid_password", [
        123456789012,
        12.5,
        True,
        False,
        ["StrongP@ssw0rd!"],
        {"password": "StrongP@ssw0rd!"},
        (1, 2, 3),
    ])
    def test_non_string_password_returns_error(self, invalid_password):
        status, result = validate_password(invalid_password)

        assert status == "error"
        assert "password" in result


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_error(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert any("12 and 72" in msg for msg in result["password"])

    def test_password_length_11_fails(self):
        password = "Aa1!aaaaaaa"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert any("12 and 72" in msg for msg in result["password"])

    def test_password_length_12_passes_length_check(self):
        password = "Aa1!aaaaaaaa"  # 12 characters, meets all complexity
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_length_72_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # 72 characters total
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_length_73_fails(self):
        password = "Aa1!" + "a" * 69  # 73 characters total
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert any("12 and 72" in msg for msg in result["password"])

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")

        assert status == "error"
        assert "password" in result

    def test_empty_string_has_multiple_errors(self):
        _, result = validate_password("")

        # Empty string fails length, lowercase, uppercase, and digit/punct checks
        assert len(result["password"]) == 4


class TestValidatePasswordComplexityLowercase:
    """Tests for lowercase character requirement."""

    def test_no_lowercase_returns_error(self):
        status, result = validate_password("STRONGP@SSW0RD!")

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_single_lowercase_passes_lowercase_check(self):
        password = "sTRONGP@SSW0RD!"

        status, result = validate_password(password)

        assert status == "ok"


class TestValidatePasswordComplexityUppercase:
    """Tests for uppercase character requirement."""

    def test_no_uppercase_returns_error(self):
        status, result = validate_password("weakpassword1!")

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_single_uppercase_passes_uppercase_check(self):
        password = "Weakpassword1!"

        status, result = validate_password(password)

        assert status == "ok"


class TestValidatePasswordComplexityDigitOrPunctuation:
    """Tests for digit or punctuation character requirement."""

    def test_no_digit_or_punctuation_returns_error(self):
        status, result = validate_password("WeakPassword")

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_digit_satisfies_requirement(self):
        password = "WeakPassword1"

        status, result = validate_password(password)

        assert status == "ok"

    @pytest.mark.parametrize("punct_char", [
        "!", "?", "@", "#", "$", "%", "^", "&", "*", "_"
    ])
    def test_each_punctuation_char_satisfies_requirement(self, punct_char):
        password = f"WeakPassword{punct_char}"

        status, result = validate_password(password)

        assert status == "ok"

    @pytest.mark.parametrize("digit_char", list("0123456789"))
    def test_each_digit_satisfies_requirement(self, digit_char):
        password = f"WeakPassword{digit_char}"

        status, result = validate_password(password)

        assert status == "ok"

    def test_unsupported_punctuation_does_not_satisfy_requirement(self):
        # '.' is not in the allowed set [!?@#$%^&*_0-9]
        password = "WeakPassword."

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple failing validations."""

    def test_weak_password_missing_upper_and_digit(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_all_complexity_errors_and_length_error(self):
        # Too short and missing uppercase/digit/punctuation
        status, result = validate_password("weak")

        assert status == "error"
        errors = result["password"]
        assert any("12 and 72" in msg for msg in errors)
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_only_uppercase_letters_missing_lower_and_digit(self):
        password = "ABCDEFGHIJKL"  # 12 chars, all uppercase

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_only_digits_missing_lower_and_upper(self):
        password = "123456789012"  # 12 digits

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_error_message_order_matches_check_order(self):
        status, result = validate_password("weak")

        expected_order = [
            "should be between 12 and 72 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]
        assert result["password"] == expected_order


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_password_unmodified_on_success(self):
        password = "StrongP@ssw0rd!"

        _, result = validate_password(password)

        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Aa1!aaaaaaaa"  # exactly 12 chars, all requirements met

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_long_valid_password(self):
        password = "Aa1!" + "b" * 68  # 72 chars total

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_all_character_types(self):
        password = "MyP@ssw0rd123"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_spaces_valid_if_complexity_met(self):
        password = "Strong Pass1!"  # contains a space, but meets all rules

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnTypeStructure:
    """Tests to verify the shape and type of the returned tuple."""

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")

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

    def test_success_payload_is_dict_with_password_key(self):
        _, payload = validate_password("StrongP@ssw0rd!")

        assert isinstance(payload, dict)
        assert "password" in payload

    def test_error_payload_is_dict_with_list_values(self):
        _, payload = validate_password(None)

        assert isinstance(payload, dict)
        for value in payload.values():
            assert isinstance(value, list)
            for item in value:
                assert isinstance(item, str)


class TestValidatePasswordEdgeCases:
    """Additional edge cases for boundary and unusual inputs."""

    def test_password_with_only_whitespace_too_short(self):
        password = "   "

        status, result = validate_password(password)

        assert status == "error"
        assert "password" in result

    def test_password_with_unicode_characters(self):
        # Unicode letters are not matched by [a-z] or [A-Z] in this regex context
        password = "Pässwörd123!"

        status, result = validate_password(password)

        # Length is 12, contains uppercase P, digits, punctuation - lowercase check
        # depends on regex matching ASCII-only [a-z]; 's','s','w','r','d' are ascii lowercase
        assert status == "ok"

    def test_password_exactly_at_boundary_lengths_combined_with_complexity(self):
        password_11_chars = "Aa1!aaaaaaa"
        password_12_chars = "Aa1!aaaaaaaa"

        status_11, result_11 = validate_password(password_11_chars)
        status_12, result_12 = validate_password(password_12_chars)

        assert status_11 == "error"
        assert status_12 == "ok"

    def test_password_with_only_special_characters_and_numbers_no_letters(self):
        password = "123456789!@#"

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
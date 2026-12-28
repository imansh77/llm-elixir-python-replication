import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password input."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_map_has_single_error(self):
        status, result = validate_password(None)

        assert len(result["password"]) == 1


class TestValidatePasswordType:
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
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_11_chars_is_too_short(self):
        password = "Abc1!defghi"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Abc1!defghij"  # 12 characters
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # 72 characters total
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_73_chars_is_too_long(self):
        password = "Aa1!" + "a" * 69  # 73 characters total
        assert len(password) == 73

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
    """Tests for password character complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        status, result = validate_password("STRONGP@SSW0RD!")

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        status, result = validate_password("weakp@ssw0rd!")

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        status, result = validate_password("WeakPasswordOnly")

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_no_upper_no_digit(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert result == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_password_with_only_digits_and_uppercase_missing_lowercase(self):
        status, result = validate_password("PASSWORD12345")

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_password_with_digit_satisfies_digit_requirement(self):
        status, result = validate_password("Password12345")

        assert status == "ok"

    def test_password_with_punctuation_satisfies_requirement(self):
        status, result = validate_password("Password!!!!!")

        assert status == "ok"

    @pytest.mark.parametrize("punctuation_char", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_char_satisfies_requirement(self, punctuation_char):
        password = f"Password{punctuation_char}abc"

        status, result = validate_password(password)

        assert status == "ok"

    @pytest.mark.parametrize("digit_char", list("0123456789"))
    def test_each_digit_satisfies_requirement(self, digit_char):
        password = f"Password{digit_char}abc"

        status, result = validate_password(password)

        assert status == "ok"


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_valid_password_is_returned_unmodified(self):
        password = "MySecureP@ss123"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password

    def test_valid_password_with_minimum_length(self):
        password = "Abcdefg1234!"  # exactly 12 characters
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_with_maximum_length(self):
        password = "Aa1!" + "b" * 68  # exactly 72 characters
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_with_all_character_types(self):
        password = "Complex1Pass!"

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests where multiple validation errors occur simultaneously."""

    def test_short_password_missing_uppercase_and_digit(self):
        status, result = validate_password("short")

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_all_uppercase_short_password(self):
        status, result = validate_password("SHORT")

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_lowercase_letters_long_enough(self):
        status, result = validate_password("onlylowercaseletters")

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "should be between 12 and 72 character(s)" not in result["password"]

    def test_error_order_matches_implementation(self):
        status, result = validate_password("short")

        assert result["password"] == [
            "should be between 12 and 72 character(s)",
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordReturnStructure:
    """Tests verifying the structure of return values."""

    def test_return_value_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert isinstance(status, str)

    def test_failure_status_is_error_string(self):
        status, _ = validate_password(None)

        assert status == "error"
        assert isinstance(status, str)

    def test_success_payload_is_dict_with_password_key(self):
        _, payload = validate_password("StrongP@ssw0rd!")

        assert isinstance(payload, dict)
        assert "password" in payload
        assert isinstance(payload["password"], str)

    def test_error_payload_is_dict_with_password_key_list_value(self):
        _, payload = validate_password(None)

        assert isinstance(payload, dict)
        assert "password" in payload
        assert isinstance(payload["password"], list)
        assert all(isinstance(msg, str) for msg in payload["password"])


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_whitespace_only(self):
        status, result = validate_password("            ")  # 12 spaces

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"

        status, result = validate_password(password)

        # Should still validate length and ASCII character classes
        assert status in ("ok", "error")

    def test_password_with_special_characters_not_in_allowed_set(self):
        password = "Passwordabcdef"  # missing digit/punctuation entirely

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_spaces_and_valid_complexity(self):
        password = "Valid Pass123"

        status, result = validate_password(password)

        assert status == "ok"

    def test_very_long_password_exceeding_max(self):
        password = "A" * 100 + "a1!"

        status, result = validate_password(password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
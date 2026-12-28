import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_password_unmodified_on_success(self):
        password = "ValidPass123!"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_minimum_length_valid_password(self):
        password = "Aa1!aaaaaaa"  # 11 chars, need to check length
        password = "Aa1!aaaaaaaa"  # 12 chars
        assert len(password) == 12
        result = validate_password(password)
        assert result[0] == "ok"

    def test_maximum_length_valid_password(self):
        password = "Aa1!" + "a" * 68  # total 72 chars
        assert len(password) == 72
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_with_all_required_character_types(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_instead_of_digit(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_various_special_characters(self):
        for special_char in "!?@#$%^&*_":
            password = f"Abcdefghij{special_char}k"
            result = validate_password(password)
            assert result[0] == "ok", f"Failed for special char: {special_char}"


class TestValidatePasswordMissing:
    """Tests for missing or None password."""

    def test_none_password_returns_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_structure(self):
        status, error_map = validate_password(None)
        assert status == "error"
        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert "can't be blank" in error_map["password"]


class TestValidatePasswordLength:
    """Tests for password length validation."""

    def test_password_too_short(self):
        password = "Short1!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_password_too_long(self):
        password = "Aa1!" + "a" * 70  # 74 chars total
        assert len(password) > 72
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!aaaaaaa"  # 11 chars
        assert len(password) == 11
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_password_exactly_73_chars_fails(self):
        password = "Aa1!" + "a" * 69  # 73 chars
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_empty_string_password(self):
        status, error_map = validate_password("")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]


class TestValidatePasswordComplexity:
    """Tests for password complexity requirements."""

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

    def test_missing_digit_or_punctuation(self):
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

    def test_only_digits_fails_multiple_checks(self):
        password = "123456789012"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one upper case character" in error_map["password"]

    def test_only_lowercase_fails_multiple_checks(self):
        password = "abcdefghijkl"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_only_uppercase_fails_multiple_checks(self):
        password = "ABCDEFGHIJKL"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]
        assert "at least one digit or punctuation character" in error_map["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for multiple simultaneous validation failures."""

    def test_short_and_missing_uppercase(self):
        password = "short1!"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors

    def test_all_complexity_checks_fail(self):
        password = "111111111111"  # only digits, 12 chars
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_short_password_missing_all_complexity(self):
        password = "1234567"  # short, only digits
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_error_map_only_contains_password_key(self):
        status, error_map = validate_password("bad")
        assert status == "error"
        assert list(error_map.keys()) == ["password"]


class TestValidatePasswordEdgeCases:
    """Tests for various edge cases."""

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"
        result = validate_password(password)
        # Should still validate based on ASCII character class matches
        assert result[0] in ("ok", "error")

    def test_password_with_only_special_characters(self):
        password = "!@#$%^&*_!@#"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_with_whitespace(self):
        password = "Valid Pass 1!"
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_with_leading_trailing_spaces_counted_in_length(self):
        password = "  Aa1!aaaaaa  "  # spaces count toward length
        result = validate_password(password)
        assert result[0] == "ok"

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_type_structure(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        status, data = result
        assert isinstance(status, str)
        assert isinstance(data, dict)

    def test_ok_return_type_structure(self):
        result = validate_password("StrongP@ssw0rd!")
        status, data = result
        assert isinstance(status, str)
        assert isinstance(data, dict)
        assert "password" in data
        assert isinstance(data["password"], str)

    def test_password_case_sensitivity(self):
        # Ensure the same character isn't miscounted for both cases
        password = "aaaaaaaaaaaA1"
        result = validate_password(password)
        assert result[0] == "ok"

    def test_boundary_length_11_to_12_transition(self):
        password_11 = "Aa1!aaaaaaa"
        password_12 = "Aa1!aaaaaaaa"
        assert len(password_11) == 11
        assert len(password_12) == 12

        result_11 = validate_password(password_11)
        result_12 = validate_password(password_12)

        assert result_11[0] == "error"
        assert result_12[0] == "ok"

    def test_boundary_length_72_to_73_transition(self):
        password_72 = "Aa1!" + "a" * 68
        password_73 = "Aa1!" + "a" * 69
        assert len(password_72) == 72
        assert len(password_73) == 73

        result_72 = validate_password(password_72)
        result_73 = validate_password(password_73)

        assert result_72[0] == "ok"
        assert result_73[0] == "error"


class TestValidatePasswordParametrized:
    """Parametrized tests covering multiple scenarios."""

    @pytest.mark.parametrize(
        "password,expected_status",
        [
            ("StrongP@ssw0rd!", "ok"),
            ("AnotherGood1!Pass", "ok"),
            (None, "error"),
            ("short1!", "error"),
            ("nouppercasehere123!", "error"),
            ("NOLOWERCASEHERE123!", "error"),
            ("NoDigitsOrPunctHere", "error"),
            ("", "error"),
        ],
    )
    def test_various_passwords(self, password, expected_status):
        status, _ = validate_password(password)
        assert status == expected_status

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_each_allowed_special_character_satisfies_complexity(self, special_char):
        password = f"Abcdefghij{special_char}k"
        status, _ = validate_password(password)
        assert status == "ok"

    @pytest.mark.parametrize("digit", "0123456789")
    def test_each_digit_satisfies_complexity(self, digit):
        password = f"Abcdefghij{digit}k"
        status, _ = validate_password(password)
        assert status == "ok"

    @pytest.mark.parametrize(
        "length",
        [1, 5, 11],
    )
    def test_too_short_lengths_fail(self, length):
        password = "Aa1!" + "a" * max(0, length - 4)
        password = password[:length]
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    @pytest.mark.parametrize(
        "length",
        [73, 80, 100],
    )
    def test_too_long_lengths_fail(self, length):
        password = "Aa1!" + "a" * (length - 4)
        assert len(password) == length
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]
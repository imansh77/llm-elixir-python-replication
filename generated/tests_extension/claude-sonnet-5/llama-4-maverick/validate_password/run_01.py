import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_minimum_length_valid_password(self):
        password = "Abcdefghij1!"  # exactly 12 chars
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_valid_password(self):
        password = "A" + "a" * 69 + "1!"  # 72 chars total
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit_only_for_third_class(self):
        result = validate_password("Abcdefghijk1")
        assert result == ("ok", {"password": "Abcdefghijk1"})

    def test_password_with_punctuation_only_for_third_class(self):
        result = validate_password("Abcdefghijk!")
        assert result == ("ok", {"password": "Abcdefghijk!"})

    def test_password_with_all_allowed_punctuation_chars(self):
        for char in "!?@#$%^&*_":
            password = f"Abcdefghij{char}k"
            result = validate_password(password)
            assert result[0] == "ok", f"Failed for char: {char}"

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ss123"
        status, data = validate_password(password)
        assert data["password"] == password
        assert status == "ok"

    def test_long_valid_password(self):
        password = "AbcDefghij1!" * 3  # well within 72 chars, complex
        assert 12 <= len(password) <= 72
        result = validate_password(password)
        assert result[0] == "ok"


class TestValidatePasswordMissing:
    """Tests for missing / None password."""

    def test_none_password_returns_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_message_is_list(self):
        status, error_map = validate_password(None)
        assert status == "error"
        assert isinstance(error_map["password"], list)
        assert error_map["password"] == ["can't be blank"]


class TestValidatePasswordLength:
    """Tests for password length validation."""

    def test_password_too_short(self):
        result = validate_password("Short1!")
        assert result[0] == "error"
        assert "should be between 12 and 72 character(s)" in result[1]["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Abcdefghij1"  # 11 chars
        assert len(password) == 11
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_password_exactly_73_chars_fails(self):
        password = "A" + "a" * 70 + "1!"  # 73 chars
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_empty_string_password(self):
        status, error_map = validate_password("")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]

    def test_single_char_password(self):
        status, error_map = validate_password("a")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in error_map["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_uppercase(self):
        status, error_map = validate_password("weakpassword1!")
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]

    def test_missing_lowercase(self):
        status, error_map = validate_password("WEAKPASSWORD1!")
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]

    def test_missing_digit_or_punctuation(self):
        status, error_map = validate_password("WeakPasswordOnly")
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_missing_uppercase_and_digit_punctuation(self):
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

    def test_all_complexity_missing_but_valid_length(self):
        # only lowercase letters, 12+ chars
        status, error_map = validate_password("abcdefghijkl")
        assert status == "error"
        errors = error_map["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_only_uppercase_letters(self):
        status, error_map = validate_password("ABCDEFGHIJKL")
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_only_digits(self):
        status, error_map = validate_password("123456789012")
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple validation failures."""

    def test_too_short_and_missing_complexity(self):
        status, error_map = validate_password("abc")
        assert status == "error"
        errors = error_map["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_errors_present_for_short_lowercase_only(self):
        status, error_map = validate_password("abc")
        errors = error_map["password"]
        assert len(errors) == 3

    def test_empty_string_all_complexity_errors(self):
        status, error_map = validate_password("")
        errors = error_map["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert len(errors) == 4


class TestValidatePasswordReturnStructure:
    """Tests verifying the shape/structure of return values."""

    def test_success_returns_tuple_of_two(self):
        result = validate_password("ValidPassword1!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple_of_two(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("ValidPassword1!")
        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_error_map_has_password_key(self):
        _, error_map = validate_password(None)
        assert "password" in error_map

    def test_success_data_has_password_key(self):
        _, data = validate_password("ValidPassword1!")
        assert "password" in data

    def test_error_map_password_value_is_list(self):
        _, error_map = validate_password("short")
        assert isinstance(error_map["password"], list)

    def test_all_error_messages_are_strings(self):
        _, error_map = validate_password("short")
        for msg in error_map["password"]:
            assert isinstance(msg, str)


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_special_chars_not_in_allowed_set(self):
        # Contains only symbols outside the [!?@#$%^&*_0-9] set, e.g. "-" "."
        status, error_map = validate_password("Abcdefghij-.")
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_password_with_unicode_characters(self):
        password = "Válidpässwörd1!"
        status, _ = validate_password(password)
        # Should still validate based on ASCII classes; length matters too
        assert status in ("ok", "error")

    def test_password_with_spaces(self):
        password = "Valid Password1!"
        status, data_or_errors = validate_password(password)
        assert status == "ok"
        assert data_or_errors["password"] == password

    def test_password_with_only_whitespace(self):
        password = " " * 12
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_case_sensitivity(self):
        # Ensure lowercase 'a' and uppercase 'A' are treated as distinct classes
        password = "aA1!aA1!aA1!"
        status, _ = validate_password(password)
        assert status == "ok"

    def test_password_all_required_classes_minimum(self):
        password = "aA1!aA1!aA1!"  # 12 chars with all classes
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize(
        "password",
        [
            "aA1!aA1!aA1!",
            "Password123!",
            "SecureP@ss99",
            "MyStr0ng#Pass",
        ],
    )
    def test_multiple_valid_passwords(self, password):
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    @pytest.mark.parametrize(
        "password",
        [
            "short",
            "alllowercase123",
            "ALLUPPERCASE123",
            "NoDigitsOrPunct",
            "",
        ],
    )
    def test_multiple_invalid_passwords(self, password):
        status, error_map = validate_password(password)
        assert status == "error"
        assert "password" in error_map
        assert len(error_map["password"]) > 0
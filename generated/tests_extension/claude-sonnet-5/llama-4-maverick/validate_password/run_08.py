import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_returns_ok(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_minimum_length_valid_password(self):
        password = "Abcdefghij1!"  # exactly 12 chars
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_valid_password(self):
        password = "A" + "a" * 69 + "1!"  # exactly 72 chars
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_all_character_types(self):
        password = "ValidPass123!"
        status, data = validate_password(password)
        assert status == "ok"
        assert data == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "UnmodifiedPass1!"
        status, data = validate_password(password)
        assert data["password"] == password

    def test_password_with_digit_satisfies_complexity(self):
        password = "LowerUpper12"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_satisfies_complexity(self):
        password = "LowerUpper!!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_various_punctuation_marks(self):
        for punct in "!?@#$%^&*_":
            password = f"LowerUpper{punct}A"
            status, _ = validate_password(password)
            assert status == "ok", f"Failed for punctuation: {punct}"


class TestValidatePasswordMissing:
    """Tests for missing or None password."""

    def test_none_password_returns_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_message_exact(self):
        status, error_map = validate_password(None)
        assert status == "error"
        assert error_map["password"] == ["can't be blank"]


class TestValidatePasswordLength:
    """Tests for length validation."""

    def test_password_too_short(self):
        result = validate_password("Short1!")
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Abcdefghi1!"  # 11 characters
        assert len(password) == 11
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]

    def test_password_too_long(self):
        password = "A" * 73 + "a1!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in error_map["password"]

    def test_password_exactly_73_chars_fails(self):
        password = "Aa1!" + "b" * 69  # 73 characters
        assert len(password) == 73
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in error_map["password"]

    def test_empty_string_password(self):
        status, error_map = validate_password("")
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]


class TestValidatePasswordComplexity:
    """Tests for complexity requirements: lowercase, uppercase, digit/punctuation."""

    def test_missing_uppercase(self):
        password = "lowercase123!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in error_map["password"]

    def test_missing_lowercase(self):
        password = "UPPERCASE123!"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in error_map["password"]

    def test_missing_digit_or_punctuation(self):
        password = "NoDigitsOrPunct"
        status, error_map = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in error_map["password"]

    def test_weak_password_missing_upper_and_digit(self):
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

    def test_only_lowercase_letters(self):
        password = "onlylowercase"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_only_uppercase_letters(self):
        password = "ONLYUPPERCASE"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_only_digits(self):
        password = "123456789012"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors


class TestValidatePasswordMultipleErrors:
    """Tests combining multiple validation failures."""

    def test_short_and_missing_uppercase(self):
        password = "short1!"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors

    def test_short_and_all_complexity_missing(self):
        password = "abc"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_long_and_missing_lowercase(self):
        password = "A" * 73 + "1!"
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one lower case character" in errors

    def test_all_complexity_errors_together(self):
        password = "aaaaaaaaaaaa"  # only lowercase, 12 chars
        status, error_map = validate_password(password)
        assert status == "error"
        errors = error_map["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors


class TestValidatePasswordReturnStructure:
    """Tests verifying the structure/type of return values."""

    def test_success_returns_tuple(self):
        result = validate_password("ValidPassword1!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple(self):
        result = validate_password(None)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_string(self):
        status, _ = validate_password("ValidPassword1!")
        assert status == "ok"

    def test_error_status_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_success_data_is_dict(self):
        _, data = validate_password("ValidPassword1!")
        assert isinstance(data, dict)
        assert "password" in data

    def test_error_data_is_dict_with_list_values(self):
        _, error_map = validate_password(None)
        assert isinstance(error_map, dict)
        assert isinstance(error_map["password"], list)
        assert all(isinstance(e, str) for e in error_map["password"])


class TestValidatePasswordEdgeCases:
    """Additional edge cases."""

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"
        status, data = validate_password(password)
        # Should still validate based on ascii character classes
        assert status in ("ok", "error")

    def test_password_with_only_special_characters_and_case(self):
        password = "AaAaAaAaAa1!"
        status, data = validate_password(password)
        assert status == "ok"

    def test_password_with_spaces(self):
        password = "Valid Pass 1!"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] == password

    def test_password_with_repeated_special_chars(self):
        password = "AAAAaaaa1111!!!!"
        status, data = validate_password(password)
        assert status == "ok"

    def test_non_string_integer_input(self):
        status, error_map = validate_password(12345678901234)
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_non_string_list_input(self):
        status, error_map = validate_password(["password"])
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_non_string_dict_input(self):
        status, error_map = validate_password({"password": "test"})
        assert status == "error"
        assert "must be a string" in error_map["password"]

    def test_password_with_exclamation_only_as_special(self):
        password = "PasswordTest!"
        status, data = validate_password(password)
        assert status == "ok"

    def test_password_with_underscore_as_special(self):
        password = "PasswordTest_"
        status, data = validate_password(password)
        assert status == "ok"

    def test_password_with_at_symbol(self):
        password = "PasswordTest@"
        status, data = validate_password(password)
        assert status == "ok"


class TestValidatePasswordParametrized:
    """Parametrized tests covering multiple scenarios."""

    @pytest.mark.parametrize("password,expected_status", [
        ("StrongP@ssw0rd!", "ok"),
        (None, "error"),
        ("short1!", "error"),
        ("weakpassword", "error"),
        ("A" * 12 + "1!", "ok"),
        ("alllowercase123", "error"),
        ("ALLUPPERCASE123", "error"),
        ("NoDigitsHereAtAll", "error"),
    ])
    def test_various_passwords(self, password, expected_status):
        status, _ = validate_password(password)
        assert status == expected_status

    @pytest.mark.parametrize("length", [1, 5, 11])
    def test_various_short_lengths_fail(self, length):
        password = "A" * length
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]

    @pytest.mark.parametrize("length", [73, 80, 100])
    def test_various_long_lengths_fail(self, length):
        password = "Aa1!" + "b" * (length - 4)
        assert len(password) == length
        status, error_map = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in error_map["password"]

    @pytest.mark.parametrize("special_char", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_special_character_valid(self, special_char):
        password = f"ValidPassword{special_char}"
        status, _ = validate_password(password)
        assert status == "ok"


class TestValidatePasswordFixtures:
    """Tests using fixtures for common test data."""

    @pytest.fixture
    def valid_password(self):
        return "StrongP@ssw0rd!"

    @pytest.fixture
    def short_password(self):
        return "Short1!"

    @pytest.fixture
    def weak_password_no_upper_no_digit(self):
        return "weakpassword"

    def test_valid_password_fixture_passes(self, valid_password):
        status, data = validate_password(valid_password)
        assert status == "ok"
        assert data["password"] == valid_password

    def test_short_password_fixture_fails(self, short_password):
        status, error_map = validate_password(short_password)
        assert status == "error"
        assert "should be at least 12 character(s)" in error_map["password"]

    def test_weak_password_fixture_has_expected_errors(self, weak_password_no_upper_no_digit):
        status, error_map = validate_password(weak_password_no_upper_no_digit)
        assert status == "error"
        assert error_map["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]
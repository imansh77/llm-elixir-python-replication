import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_does_not_include_other_errors(self):
        status, result = validate_password(None)

        assert status == "error"
        assert len(result["password"]) == 1
        assert "can't be blank" in result["password"]


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert any("12 character" in msg for msg in result["password"])

    def test_password_exactly_11_characters_fails(self):
        password = "Aa1!Aa1!Aa1"  # 11 chars
        status, result = validate_password(password)

        assert status == "error"
        assert any("12 character" in msg for msg in result["password"])

    def test_password_exactly_12_characters_passes_length_check(self):
        password = "Aa1!Aa1!Aa1!"  # 12 chars, meets all complexity
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_characters_passes(self):
        password = "Aa1!" * 18  # 72 chars, meets complexity
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_characters_fails(self):
        password = "Aa1!" * 18 + "X"  # 73 chars
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert any("12 character" in msg for msg in result["password"])

    def test_empty_string_password_fails_length_and_complexity(self):
        status, result = validate_password("")

        assert status == "error"
        assert any("12 character" in msg for msg in result["password"])
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character-type complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        password = "STRONGP@SSW0RD!"  # no lowercase, valid length
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        password = "strongp@ssw0rd!"  # no uppercase
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        password = "StrongPasswordOnly"  # only letters
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_multiple_complexity_types(self):
        password = "weakpasswordwithoutnumbersoruppercase"
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_all_complexity_missing_but_length_ok(self):
        password = "aaaaaaaaaaaa"  # 12 chars, all lowercase only
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]


class TestValidatePasswordSuccess:
    """Tests for valid, strong passwords."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "AnotherGood1@Password"
        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password

    def test_password_with_all_required_char_types_digit_variant(self):
        password = "Abcdefghij1k"  # lower, upper, digit
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_punctuation_variant(self):
        password = "Abcdefghij!k"  # lower, upper, punctuation
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_each_allowed_punctuation_symbol(self):
        symbols = "!?@#$%^&*_"
        for symbol in symbols:
            password = f"Abcdefghij{symbol}k"  # 12 chars, valid complexity
            status, result = validate_password(password)

            assert status == "ok", f"Failed for symbol: {symbol}"
            assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple validation failures."""

    def test_weak_password_missing_upper_and_digit(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_short_and_missing_complexity(self):
        password = "abc"  # too short, missing upper and digit/punct
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert any("12 character" in msg for msg in errors)
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_errors_present_for_bad_short_uppercase_only(self):
        password = "ABC"  # too short, uppercase only
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert any("12 character" in msg for msg in errors)
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors


class TestValidatePasswordReturnType:
    """Tests verifying the structural contract of the return value."""

    def test_success_return_is_tuple_of_length_two(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_is_tuple_of_length_two(self):
        result = validate_password(None)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_error_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_error_map_has_password_key_list_value(self):
        _, error_map = validate_password(None)

        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert all(isinstance(item, str) for item in error_map["password"])

    def test_success_map_has_password_key_string_value(self):
        password = "StrongP@ssw0rd!"
        _, data = validate_password(password)

        assert "password" in data
        assert isinstance(data["password"], str)


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_only_whitespace_fails_complexity(self):
        password = " " * 12  # 12 chars, no letters/digits
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"  # contains non-ascii chars, 12 chars
        status, result = validate_password(password)

        # Should still pass since it has lower, upper, digit/punctuation
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_special_chars_not_in_allowed_set(self):
        # Uses only letters and a character not in the allowed punctuation set
        password = "Abcdefghijk~"  # tilde not in allowed set
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_exactly_meets_all_requirements_at_minimum_length(self):
        password = "aA1!aA1!aA1!"  # 12 chars, all types present
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_long_valid_password_at_boundary(self):
        password = "Aa1!" * 18  # 72 chars
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}
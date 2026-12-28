import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_map_has_single_message(self):
        status, result = validate_password(None)

        assert status == "error"
        assert len(result["password"]) == 1


class TestValidatePasswordTypeValidation:
    """Tests for non-string password inputs."""

    @pytest.mark.parametrize("invalid_password", [123, 12.5, True, [], {}, ()])
    def test_non_string_password_returns_error(self, invalid_password):
        status, result = validate_password(invalid_password)

        assert status == "error"
        assert "password" in result
        assert result["password"] == ["must be a string"]


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_length_error(self):
        short_password = "Short1!"  # less than 12 chars
        status, result = validate_password(short_password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_too_long_returns_length_error(self):
        long_password = "A" * 60 + "a" * 10 + "1!" + "x" * 5  # over 72 chars
        assert len(long_password) > 72
        status, result = validate_password(long_password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_12_characters_length_ok(self):
        password = "Abcdefgh1!jk"  # exactly 12 chars, meets all complexity
        assert len(password) == 12
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_characters_length_ok(self):
        base = "Aa1!" * 18  # 4 * 18 = 72 chars
        assert len(base) == 72
        status, result = validate_password(base)

        assert status == "ok"
        assert result == {"password": base}

    def test_password_11_characters_fails(self):
        password = "Abcdefg1!jk"[:11]  # force to 11 chars
        assert len(password) == 11
        status, result = validate_password(password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_73_characters_fails(self):
        password = "Aa1!" * 18 + "x"  # 73 chars
        assert len(password) == 73
        status, result = validate_password(password)

        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password_fails_multiple_validations(self):
        status, result = validate_password("")

        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        password = "STRONGP@SSW0RD"  # no lowercase
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        password = "weakp@ssw0rd123"  # no uppercase
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        password = "WeakPasswordOnly"  # no digit/punctuation
        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_missing_upper_and_digit(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_password_with_only_lowercase_and_length_ok(self):
        password = "abcdefghijkl"  # 12 chars, all lowercase
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_with_only_uppercase_and_length_ok(self):
        password = "ABCDEFGHIJKL"  # 12 chars, all uppercase
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_various_punctuation_characters_satisfy_complexity(self, special_char):
        password = f"Abcdefghijk{special_char}"
        assert len(password) == 12
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_various_digit_characters_satisfy_complexity(self, digit):
        password = f"Abcdefghijk{digit}"
        assert len(password) == 12
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ssw0rd"
        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "AnotherGood1Pass",
            "Complex1ty#Check",
            "MixedCase123$$$",
            "Valid_Password99",
        ],
    )
    def test_multiple_valid_passwords_return_ok(self, password):
        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple validation failures."""

    def test_short_and_missing_upper_and_digit(self):
        password = "weak"  # too short, no upper, no digit
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_uppercase_short_password(self):
        password = "SHORT"  # too short, no lower, no digit
        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_error_map_only_contains_password_key(self):
        status, result = validate_password("bad")

        assert status == "error"
        assert list(result.keys()) == ["password"]

    def test_error_messages_are_list_of_strings(self):
        status, result = validate_password("bad")

        assert status == "error"
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])


class TestValidatePasswordReturnType:
    """Tests verifying the structural contract of the return value."""

    def test_return_value_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert status == "ok"

    def test_failure_status_is_error_string(self):
        status, _ = validate_password(None)

        assert status == "error"

    def test_success_data_is_dict_with_password_key(self):
        _, data = validate_password("StrongP@ssw0rd!")

        assert isinstance(data, dict)
        assert "password" in data

    def test_failure_data_is_dict_with_password_key(self):
        _, data = validate_password(None)

        assert isinstance(data, dict)
        assert "password" in data
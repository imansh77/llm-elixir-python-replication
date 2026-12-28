import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing/None/empty password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_input_returns_error(self):
        status, result = validate_password(12345)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_list_input_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_characters_fails(self):
        password = "Abc123!" + "x" * 4  # length 11
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_characters_passes_length_check(self):
        password = "Abcdef1!ghij"  # length 12
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_characters_passes_length_check(self):
        password = "Aa1!" + "x" * 68  # length 72
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_73_characters_fails(self):
        password = "Aa1!" + "x" * 69  # length 73
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_too_long(self):
        password = "A" * 40 + "a" * 40 + "1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase(self):
        password = "STRONGP@SSW0RD!"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase(self):
        password = "strongp@ssw0rd!"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation(self):
        password = "StrongPasswordOnly"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_multiple_errors(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_password_with_digit_satisfies_complexity(self):
        password = "StrongPassw0rd"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_punctuation_satisfies_complexity(self):
        password = "StrongPassword!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("symbol", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_symbol_satisfies_complexity(self, symbol):
        password = f"StrongPassword{symbol}"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_unsupported_punctuation_does_not_satisfy_complexity(self):
        # '.' is not in the allowed punctuation set
        password = "StrongPassword."
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for valid password scenarios."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "AnotherValid1!Pass"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Aa1!bbbbbbbb"  # length 12, has all requirements
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_whitespace_characters_valid(self):
        password = "Strong Pass1!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordCombinedErrors:
    """Tests for scenarios triggering multiple simultaneous errors."""

    def test_short_password_missing_all_complexity(self):
        password = "short"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_only_uppercase_letters_short(self):
        password = "SHORTPW"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_too_long_and_missing_complexity(self):
        password = "a" * 80
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_error_order_length_then_case_then_digit(self):
        password = "short"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        # Ensure length error comes first, followed by case/digit errors.
        assert errors[0] == "should be at least 12 character(s)"


class TestValidatePasswordReturnTypes:
    """Tests to ensure correct return types and structures."""

    def test_success_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_type_is_tuple(self):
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

    def test_error_map_value_is_list(self):
        _, result = validate_password("weak")
        assert isinstance(result["password"], list)
        for msg in result["password"]:
            assert isinstance(msg, str)

    def test_ok_map_value_is_string(self):
        _, result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result["password"], str)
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

    def test_non_string_password_returns_error(self):
        status, result = validate_password(12345678901234)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length-related validation."""

    def test_password_too_short(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_minimum_length_valid(self):
        # 12 chars, includes lower, upper, digit
        password = "Aa1234567890"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_too_long(self):
        password = "A" * 40 + "a" * 40 + "1" * 5  # 85 chars
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_exactly_maximum_length_valid(self):
        # 72 chars total, includes lower, upper, digit
        password = "Aa1" + "b" * 69
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_one_over_maximum_length_invalid(self):
        password = "Aa1" + "b" * 70  # 73 chars
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_one_under_minimum_length_invalid(self):
        password = "Aa123456789"  # 11 chars
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase_character(self):
        password = "STRONGPASS1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_character(self):
        password = "weakpassword1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation(self):
        password = "WeakPasswordOnly"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_multiple_requirements(self):
        password = "weakpassword"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_digit_satisfies_complexity(self):
        password = "ValidPassword1"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_punctuation_characters_satisfy_complexity(self, punct):
        password = f"ValidPassword{punct}"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_unsupported_punctuation_does_not_satisfy_complexity(self):
        # '.' is not in the allowed punctuation set and has no digit
        password = "ValidPassword."
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_strong_password_returns_ok(self):
        password = "StrongP@ssw0rd!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_on_success(self):
        password = "AnotherStrong1!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert isinstance(result["password"], str)

    def test_minimum_valid_password_all_requirements_met(self):
        password = "Abcdefghij1!"  # 12 characters
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordCombinedErrors:
    """Tests for multiple simultaneous validation failures."""

    def test_short_password_missing_uppercase_and_digit(self):
        password = "shortpwd"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_complexity_errors_but_valid_length(self):
        password = "111111111111"  # digits only, 12 chars
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "should be at least 12 character(s)" not in errors

    def test_too_long_and_missing_complexity(self):
        password = "1" * 80  # only digits, too long
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_error_message_order_matches_expected(self):
        password = "weakpassword"
        status, result = validate_password(password)
        assert status == "error"
        assert result == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }


class TestValidatePasswordReturnType:
    """Tests to ensure return type structure is consistent."""

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_result_structure(self):
        status, result = validate_password(None)
        assert isinstance(status, str)
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_ok_result_structure(self):
        status, result = validate_password("StrongP@ssw0rd!")
        assert isinstance(status, str)
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], str)
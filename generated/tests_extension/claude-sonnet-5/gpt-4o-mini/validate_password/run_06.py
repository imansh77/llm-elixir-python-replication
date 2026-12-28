import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing/None/invalid-type password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_password_integer(self):
        status, result = validate_password(12345678901234)
        assert status == "error"
        assert "password" in result
        assert "must be a string" in result["password"]

    def test_non_string_password_list(self):
        status, result = validate_password(["StrongP@ssw0rd!"])
        assert status == "error"
        assert result["password"] == ["must be a string"]

    def test_non_string_password_dict(self):
        status, result = validate_password({"password": "StrongP@ssw0rd!"})
        assert status == "error"
        assert result["password"] == ["must be a string"]


class TestValidatePasswordLength:
    """Tests for length constraints (12-72 characters)."""

    def test_password_too_short(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_length_11_fails(self):
        password = "Aa1!aaaaaaa"  # 11 chars
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_length_12_passes_length_check(self):
        password = "Aa1!aaaaaaaa"  # 12 chars
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_length_72_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # total 72 chars
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_length_73_fails(self):
        password = "Aa1!" + "a" * 69  # total 73 chars
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password(self):
        status, result = validate_password("")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase(self):
        status, result = validate_password("STRONGP@SSW0RD!")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase(self):
        status, result = validate_password("weakpassword1!")
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation(self):
        status, result = validate_password("WeakPasswordOnly")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_no_upper_no_digit(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_only_lowercase_letters(self):
        status, result = validate_password("onlylowercaseletters")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_only_uppercase_letters(self):
        status, result = validate_password("ONLYUPPERCASELETTERS")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one upper case character" not in result["password"]

    def test_only_digits(self):
        status, result = validate_password("123456789012")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]

    def test_digit_satisfies_complexity(self):
        status, result = validate_password("StrongPassword1")
        assert status == "ok"

    def test_punctuation_satisfies_complexity(self):
        status, result = validate_password("StrongPassword!")
        assert status == "ok"

    @pytest.mark.parametrize("symbol", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_symbol(self, symbol):
        password = f"StrongPassword{symbol}"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_disallowed_punctuation_does_not_satisfy_complexity(self):
        # '.' is not in the allowed punctuation set
        status, result = validate_password("StrongPassword.")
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
        password = "AnotherStr0ngPass!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password(self):
        password = "Aa1!aaaaaaaa"  # exactly 12 chars, all complexity satisfied
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "Aa1!" + "a" * 68  # exactly 72 chars
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_all_character_types_and_extra_length(self):
        password = "Sup3rSecureP@ssw0rd!2024"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple simultaneous validation errors."""

    def test_short_and_missing_uppercase(self):
        status, result = validate_password("weak1!")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_short_and_missing_all_complexity(self):
        status, result = validate_password("aaaaaaa")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_errors_present_for_too_short_all_uppercase_no_digit(self):
        status, result = validate_password("SHORT")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors

    def test_too_long_and_missing_complexity(self):
        password = "a" * 80
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordReturnType:
    """Tests to verify the structure and type of the return value."""

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"

    def test_failure_status_is_error_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_error_map_values_are_lists(self):
        _, result = validate_password(None)
        assert isinstance(result["password"], list)
        for msg in result["password"]:
            assert isinstance(msg, str)

    def test_success_map_has_password_key(self):
        _, result = validate_password("StrongP@ssw0rd!")
        assert "password" in result
        assert isinstance(result["password"], str)
import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or blank password inputs."""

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

    def test_list_input_returns_error(self):
        status, result = validate_password(["password"])
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length constraint validations."""

    def test_password_too_short(self):
        status, result = validate_password("Sh0rt!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!" + "b" * 7  # 11 characters
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!" + "b" * 8  # 12 characters
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" + "b" * 68  # 72 characters
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails(self):
        password = "Aa1!" + "b" * 69  # 73 characters
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_way_too_long(self):
        password = "Aa1!" + "b" * 200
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

    def test_weak_password_no_upper_no_digit_punct(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_lowercase_fails_multiple_checks(self):
        password = "onlylowercasechars"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_digit_satisfies_complexity(self):
        password = "StrongPassword1"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_punctuation_satisfies_complexity(self):
        password = "StrongPassword!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("punct", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_allowed_punctuation_satisfies_complexity(self, punct):
        password = f"StrongPassword{punct}"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_unsupported_punctuation_does_not_satisfy_digit_punct_requirement(self):
        # '.' is not in the allowed punctuation set, and no digit present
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
        password = "AnotherGood1Pass!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password

    def test_minimum_valid_password(self):
        password = "Aa1!Aa1!Aa1!"  # exactly 12 chars, meets all complexity
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "Aa1!" * 18  # 72 chars
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests confirming multiple validation errors are aggregated."""

    def test_short_and_missing_upper(self):
        password = "short1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_short_and_missing_digit_punct_and_upper(self):
        password = "short"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_uppercase_digits_only_no_lower(self):
        password = "ABCDEFG12345"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_error_map_structure(self):
        status, result = validate_password("bad")
        assert status == "error"
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])


class TestValidatePasswordReturnType:
    """Tests to ensure the return type structure is correct."""

    def test_returns_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_ok_status_is_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_string(self):
        status, _ = validate_password(None)
        assert status == "error"
        assert isinstance(status, str)

    def test_success_dict_has_only_password_key(self):
        _, result = validate_password("StrongP@ssw0rd!")
        assert set(result.keys()) == {"password"}

    def test_error_dict_has_only_password_key(self):
        _, result = validate_password(None)
        assert set(result.keys()) == {"password"}
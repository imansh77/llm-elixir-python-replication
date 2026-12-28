import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_map_has_only_password_key(self):
        _, result = validate_password(None)
        assert list(result.keys()) == ["password"]


class TestValidatePasswordTypeValidation:
    """Tests for non-string password inputs."""

    @pytest.mark.parametrize("bad_password", [123, 12.5, [], {}, True, False])
    def test_non_string_password_returns_error(self, bad_password):
        status, result = validate_password(bad_password)
        assert status == "error"
        assert result == {"password": ["must be a string"]}


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!Aa1!Aa1"  # 11 chars
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!Aa1!Aa1!"  # 12 chars, meets all complexity
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" * 18  # 72 chars
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_73_chars_fails(self):
        password = "Aa1!" * 18 + "X"  # 73 chars
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password_fails_length_and_complexity(self):
        status, result = validate_password("")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase(self):
        status, result = validate_password("STRONGP@SSW0RD!")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase(self):
        status, result = validate_password("strongp@ssw0rd!")
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation(self):
        status, result = validate_password("StrongPasswordOnly")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_multiple_errors(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_complexity_missing_only_length_ok(self):
        # 12+ chars, all same lowercase letter - missing upper and digit/punct
        status, result = validate_password("aaaaaaaaaaaa")
        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "should be between 12 and 72 character(s)" not in errors

    def test_digit_satisfies_third_requirement(self):
        status, result = validate_password("Abcdefghijk1")
        assert status == "ok"

    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_punctuation_chars_satisfy_requirement(self, punct):
        password = f"Abcdefghijk{punct}"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_unsupported_punctuation_does_not_satisfy_requirement(self):
        # '.' is not in the allowed punctuation set
        status, result = validate_password("Abcdefghijk.")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for valid password inputs."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ss123"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password(self):
        password = "Aa1aaaaaaaaa"  # 12 chars, has lower, upper, digit
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "A" + "a" * 69 + "1a"  # 72 chars
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_with_spaces_is_valid_if_complexity_met(self):
        password = "Strong Pass1"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters(self):
        password = "StrongP@ss1é"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnStructure:
    """Tests for the general structure and typing of the return value."""

    def test_return_is_tuple(self):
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
        _, result = validate_password("short")
        assert isinstance(result["password"], list)
        for message in result["password"]:
            assert isinstance(message, str)

    def test_success_result_is_dict_with_password_key(self):
        _, result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, dict)
        assert "password" in result


class TestValidatePasswordExampleCases:
    """Tests directly derived from specification examples."""

    def test_example_missing_password(self):
        assert validate_password(None) == ("error", {"password": ["can't be blank"]})

    def test_example_weak_password(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert set(result["password"]) == {
            "at least one upper case character",
            "at least one digit or punctuation character",
        }

    def test_example_strong_password(self):
        assert validate_password("StrongP@ssw0rd!") == ("ok", {"password": "StrongP@ssw0rd!"})
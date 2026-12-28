import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_key_present(self):
        status, result = validate_password(None)
        assert "password" in result
        assert isinstance(result["password"], list)


class TestValidatePasswordType:
    """Tests for non-string password inputs."""

    @pytest.mark.parametrize("bad_input", [123, 12.5, True, False, [], {}, ()])
    def test_non_string_password_returns_error(self, bad_input):
        status, result = validate_password(bad_input)
        assert status == "error"
        assert "password" in result
        assert isinstance(result["password"], list)
        assert len(result["password"]) > 0


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_error(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails_length(self):
        password = "Aa1!aaaaaaa"
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length(self):
        password = "Aa1!aaaaaaaa"
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_exactly_72_chars_passes_length(self):
        password = "Aa1!" + "a" * 68
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"

    def test_password_73_chars_fails_length(self):
        password = "Aa1!" + "a" * 69
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_too_long_returns_error(self):
        password = "A" * 100 + "a1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password_returns_multiple_errors(self):
        status, result = validate_password("")
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for password character complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        status, result = validate_password("STRONGP@SSW0RD!")
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        status, result = validate_password("strongp@ssw0rd!")
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        status, result = validate_password("StrongPasswordOnly")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_no_upper_no_digit(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_only_uppercase_returns_multiple_errors(self):
        status, result = validate_password("UPPERCASEONLY")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_digits_returns_multiple_errors(self):
        status, result = validate_password("123456789012")
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_digit_satisfies_complexity(self):
        status, result = validate_password("Password12345")
        assert status == "ok"

    def test_punctuation_satisfies_complexity(self):
        status, result = validate_password("Password!!!!!")
        assert status == "ok"

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_each_allowed_special_char_satisfies_complexity(self, special_char):
        password = f"Password{special_char}abc"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_disallowed_special_char_does_not_satisfy_digit_punct(self):
        # '.' is not in the allowed set [!?@#$%^&*_0-9]
        status, result = validate_password("Passwordabc.")
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_password_unmodified_on_success(self):
        password = "AnotherStrong1!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password

    def test_password_unmodified_case_preserved(self):
        password = "MiXeDCaSePa$$1"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password

    def test_minimal_valid_password(self):
        password = "Aa1!aaaaaaaa"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_long_valid_password(self):
        password = "A" * 30 + "a" * 30 + "1!" + "b" * 10
        assert len(password) <= 72
        status, result = validate_password(password)
        assert status == "ok"


class TestValidatePasswordErrorStructure:
    """Tests verifying the structure and content of error responses."""

    def test_error_map_is_dict(self):
        status, result = validate_password(None)
        assert isinstance(result, dict)

    def test_error_values_are_lists(self):
        status, result = validate_password("short")
        assert isinstance(result["password"], list)
        for msg in result["password"]:
            assert isinstance(msg, str)

    def test_ok_result_is_dict_with_password_key(self):
        status, result = validate_password("ValidPassword1!")
        assert isinstance(result, dict)
        assert "password" in result

    def test_return_type_is_tuple(self):
        result = validate_password("ValidPassword1!")
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_status_string(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_ok_status_string(self):
        status, _ = validate_password("ValidPassword1!")
        assert status == "ok"


class TestValidatePasswordCombinedErrors:
    """Tests for combinations of multiple validation failures."""

    def test_short_and_missing_upper_and_digit(self):
        status, result = validate_password("weak")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_complexity_failures_but_correct_length(self):
        # 12 chars, all same character, fails all complexity checks
        status, result = validate_password("############")
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        # '#' is in the allowed punctuation set, so digit/punct check should pass
        assert "at least one digit or punctuation character" not in errors

    def test_short_password_all_uppercase_letters_only(self):
        status, result = validate_password("SHORT")
        assert status == "error"
        errors = result["password"]
        assert "should be between 12 and 72 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors
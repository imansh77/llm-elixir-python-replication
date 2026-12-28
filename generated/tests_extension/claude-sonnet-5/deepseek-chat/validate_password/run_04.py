import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing or None password values."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_has_single_message(self):
        status, result = validate_password(None)

        assert len(result["password"]) == 1


class TestValidatePasswordType:
    """Tests for non-string password inputs."""

    def test_integer_password_returns_error(self):
        status, result = validate_password(12345678901234)

        assert status == "error"
        assert "password" in result
        assert "must be a string" in result["password"]

    def test_list_password_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])

        assert status == "error"
        assert "must be a string" in result["password"]

    def test_dict_password_returns_error(self):
        status, result = validate_password({"pwd": "StrongP@ssw0rd!"})

        assert status == "error"
        assert "must be a string" in result["password"]

    def test_float_password_returns_error(self):
        status, result = validate_password(123.456)

        assert status == "error"
        assert "must be a string" in result["password"]


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_error(self):
        status, result = validate_password("Short1!")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Abc12345!@#"  # 11 characters
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Abcdefg123!@"  # 12 characters
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_exactly_72_chars_passes_length_check(self):
        # Build a 72-character valid password
        base = "Aa1!" * 18  # 4 * 18 = 72 chars
        assert len(base) == 72

        status, result = validate_password(base)

        assert status == "ok"
        assert result == {"password": base}

    def test_password_73_chars_fails(self):
        base = "Aa1!" * 18 + "x"  # 73 chars
        assert len(base) == 73

        status, result = validate_password(base)

        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_too_long_returns_error(self):
        password = "A" * 40 + "a" * 40 + "1!"  # far exceeds 72

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_empty_string_password_returns_multiple_errors(self):
        status, result = validate_password("")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_uppercase_and_digit_punct(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert result == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_missing_lowercase(self):
        status, result = validate_password("STRONGPASS1!")

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase(self):
        status, result = validate_password("strongpass1!")

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punct(self):
        status, result = validate_password("StrongPassword")

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_lower_and_upper(self):
        status, result = validate_password("123456789012")

        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_all_complexity_missing_but_correct_length(self):
        # 12 lowercase-only characters that also fail upper/digit checks
        status, result = validate_password("abcdefghijkl")

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    @pytest.mark.parametrize("punct_char", list("!?@#$%^&*_"))
    def test_various_punctuation_characters_satisfy_requirement(self, punct_char):
        password = f"StrongPassw{punct_char}rd"
        assert len(password) >= 12

        status, result = validate_password(password)

        assert status == "ok"

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_various_digits_satisfy_requirement(self, digit):
        password = f"StrongPassw{digit}rd"
        assert len(password) >= 12

        status, result = validate_password(password)

        assert status == "ok"


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")

        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_valid_password_unmodified(self):
        password = "MySecure123!Pass"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Aa1!aaaaaaaa"  # 12 chars, meets all requirements
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_only_digit_complexity(self):
        password = "Abcdefghijk1"

        status, result = validate_password(password)

        assert status == "ok"

    def test_password_with_only_punctuation_complexity(self):
        password = "Abcdefghijk!"

        status, result = validate_password(password)

        assert status == "ok"

    def test_long_valid_password(self):
        password = "A" * 20 + "a" * 20 + "1" * 20 + "!" * 10  # 70 chars
        assert 12 <= len(password) <= 72

        status, result = validate_password(password)

        assert status == "ok"


class TestValidatePasswordReturnStructure:
    """Tests verifying the overall structure of return values."""

    def test_returns_tuple(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_status_is_string(self):
        status, _ = validate_password(None)

        assert isinstance(status, str)
        assert status == "error"

    def test_ok_status_is_string(self):
        status, _ = validate_password("StrongP@ssw0rd!")

        assert isinstance(status, str)
        assert status == "ok"

    def test_error_map_has_password_key(self):
        _, result = validate_password("short")

        assert "password" in result
        assert isinstance(result["password"], list)

    def test_ok_result_has_password_key(self):
        _, result = validate_password("StrongP@ssw0rd!")

        assert "password" in result
        assert isinstance(result["password"], str)

    def test_error_messages_are_all_strings(self):
        _, result = validate_password("short")

        assert all(isinstance(msg, str) for msg in result["password"])
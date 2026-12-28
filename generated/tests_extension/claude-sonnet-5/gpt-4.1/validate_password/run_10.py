"""
Comprehensive pytest test suite for validate_password implementation.
"""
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

    def test_non_string_input_int_returns_error(self):
        status, result = validate_password(12345678901234)

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_input_list_returns_error(self):
        status, result = validate_password(["StrongP@ssw0rd!"])

        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_input_dict_returns_error(self):
        status, result = validate_password({"password": "StrongP@ssw0rd!"})

        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Sh0rt!")

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!aaaaaaa"  # 11 chars
        assert len(password) == 11

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!aaaaaaaa"  # 12 chars, meets all complexity too
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # total length 72
        assert len(password) == 72

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length_check(self):
        password = "Aa1!" + "a" * 69  # total length 73
        assert len(password) == 73

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_way_too_long_fails(self):
        password = "Aa1!" + "a" * 200

        status, result = validate_password(password)

        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

    def test_missing_lowercase_returns_error(self):
        password = "STRONG1PASS!"  # no lowercase, length 12

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        password = "weakpassword1!"  # no uppercase

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        password = "WeakPasswordOnly"  # no digit/punctuation

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_missing_uppercase_and_digit_returns_both_errors(self):
        status, result = validate_password("weakpassword")

        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_all_complexity_missing_but_correct_length(self):
        password = "aaaaaaaaaaaa"  # 12 lowercase letters only

        status, result = validate_password(password)

        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_satisfies_complexity(self, punct):
        password = f"StrongPassw{punct}"  # 12 chars total, has upper/lower/punct
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_each_digit_satisfies_complexity(self, digit):
        password = f"StrongPassw{digit}"  # 12 chars total
        assert len(password) == 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_disallowed_special_character_does_not_satisfy_complexity(self):
        # '.' is not in the allowed punctuation set, and no digit present
        password = "StrongPassw."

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
        password = "Sup3rSecure!Pass"

        status, result = validate_password(password)

        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password_all_constraints_met(self):
        password = "Aa1!aaaaaaaa"  # exactly 12 chars, all complexity met

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_unicode_characters_and_valid_complexity(self):
        password = "StrongPäss1!"  # includes non-ascii but meets ascii rules
        assert len(password) >= 12

        status, result = validate_password(password)

        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests combining multiple simultaneous validation failures."""

    def test_short_and_missing_uppercase(self):
        password = "weak1!"  # too short, no uppercase

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors

    def test_short_and_missing_all_complexity(self):
        password = "aaaaa"  # too short, only lowercase

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_long_and_missing_digit(self):
        password = "A" * 40 + "a" * 40  # 80 chars, upper/lower present, no digit/punct

        status, result = validate_password(password)

        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one digit or punctuation character" in errors

    def test_error_order_matches_specification(self):
        # Ensures error ordering: length, lower, upper, digit/punctuation
        password = "AAAAAAAAAAAA"  # too... wait 12 chars all upper, no lower/digit

        status, result = validate_password(password)

        assert status == "error"
        assert result["password"] == [
            "at least one lower case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordReturnType:
    """Tests validating the structural contract of the return value."""

    def test_returns_tuple_on_success(self):
        result = validate_password("StrongP@ssw0rd!")

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_returns_tuple_on_error(self):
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

    def test_error_map_has_password_key_list_of_strings(self):
        _, error_map = validate_password("short")

        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert all(isinstance(msg, str) for msg in error_map["password"])

    def test_success_map_has_password_key_string_value(self):
        _, ok_map = validate_password("StrongP@ssw0rd!")

        assert "password" in ok_map
        assert isinstance(ok_map["password"], str)
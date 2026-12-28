import pytest
from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests for missing/blank password inputs."""

    def test_none_password_returns_error(self):
        status, result = validate_password(None)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        status, result = validate_password("")
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordTypeHandling:
    """Tests for non-string inputs."""

    @pytest.mark.parametrize("invalid_input", [123, 12.5, True, False, [], {}, ()])
    def test_non_string_password_returns_cant_be_blank(self, invalid_input):
        status, result = validate_password(invalid_input)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests for length constraint validations."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Sh0rt!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails(self):
        password = "Aa1!" + "a" * 7  # 11 chars total
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length_check(self):
        password = "Aa1!aaaaaaaa"  # 12 chars
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length_check(self):
        password = "Aa1!" + "a" * 68  # 72 chars total
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_73_chars_fails_length_check(self):
        password = "Aa1!" + "a" * 69  # 73 chars total
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_very_long_password_returns_length_error(self):
        password = "Aa1!" + "a" * 200
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity validations."""

    def test_missing_lowercase_returns_error(self):
        password = "STRONGP@SSW0RD!"  # no lowercase
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase_returns_error(self):
        password = "strongp@ssw0rd!"  # no uppercase
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_or_punctuation_returns_error(self):
        password = "StrongPasswordOnly"  # no digit/punctuation
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_missing_upper_and_digit(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    @pytest.mark.parametrize("punct", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_each_allowed_punctuation_satisfies_complexity(self, punct):
        password = f"Password{punct}abc"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_digit_satisfies_complexity(self):
        password = "Password1abc"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_disallowed_punctuation_does_not_satisfy_complexity(self):
        # Using punctuation not in allowed set, with no digit either
        password = "Passwordabc.def"
        status, result = validate_password(password)
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_valid_password_unmodified(self):
        password = "ValidPass123!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimum_valid_password(self):
        password = "Aa1!aaaaaaaa"  # 12 chars, meets all requirements
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_maximum_valid_password(self):
        password = "Aa1!" + "a" * 68  # 72 chars, meets all requirements
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple validation failures."""

    def test_short_and_no_uppercase(self):
        password = "short1!"
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_short_no_upper_no_digit(self):
        password = "short"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_lowercase_short_password_has_three_errors(self):
        password = "abc"
        status, result = validate_password(password)
        assert status == "error"
        assert len(result["password"]) == 3

    def test_long_password_missing_all_complexity(self):
        password = "a" * 80  # too long, all lowercase, no digit/punct, no upper
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_error_order_matches_expected_sequence(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]


class TestValidatePasswordReturnStructure:
    """Tests validating the general structure/type of the return value."""

    def test_return_is_tuple(self):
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
        _, result = validate_password("weak")
        assert "password" in result
        assert isinstance(result["password"], list)

    def test_ok_map_has_password_key(self):
        _, result = validate_password("StrongP@ssw0rd!")
        assert "password" in result
        assert isinstance(result["password"], str)

    def test_error_messages_are_all_strings(self):
        _, result = validate_password("weak")
        assert all(isinstance(msg, str) for msg in result["password"])
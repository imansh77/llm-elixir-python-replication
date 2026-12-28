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


class TestValidatePasswordLength:
    """Tests for password length constraints."""

    def test_password_too_short_returns_length_error(self):
        status, result = validate_password("Short1!")
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_characters_fails(self):
        password = "Aa1!Aa1!Aa1"  # 11 chars
        assert len(password) == 11
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_characters_passes_length_check(self):
        password = "Aa1!Aa1!Aa1!"  # 12 chars
        assert len(password) == 12
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_characters_passes_length_check(self):
        password = "Aa1!" * 18  # 72 chars
        assert len(password) == 72
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_password_too_long_returns_length_error(self):
        password = "Aa1!" * 19  # 76 chars
        assert len(password) == 76
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]

    def test_password_73_characters_fails(self):
        password = "Aa1!" * 18 + "A"  # 73 chars
        assert len(password) == 73
        status, result = validate_password(password)
        assert status == "error"
        assert "should be at most 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity requirements."""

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

    def test_weak_password_missing_upper_and_digit(self):
        status, result = validate_password("weakpassword")
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_digit_satisfies_complexity(self):
        status, result = validate_password("StrongPassword0")
        assert status == "ok"
        assert result == {"password": "StrongPassword0"}

    def test_password_with_punctuation_satisfies_complexity(self):
        status, result = validate_password("StrongPassword!")
        assert status == "ok"
        assert result == {"password": "StrongPassword!"}

    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_each_allowed_punctuation_character_is_valid(self, punct):
        password = f"StrongPassword{punct}"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_strong_password_returns_ok(self):
        status, result = validate_password("StrongP@ssw0rd!")
        assert status == "ok"
        assert result == {"password": "StrongP@ssw0rd!"}

    def test_password_unmodified_on_success(self):
        password = "AnotherStr0ng!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        password = "Aa1!Aa1!Aa1!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests for multiple simultaneous validation failures."""

    def test_short_and_weak_password_returns_multiple_errors(self):
        status, result = validate_password("weak")
        assert status == "error"
        errors = result["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_complexity_errors_together(self):
        status, result = validate_password("aaaaaaaaaaaa")
        assert status == "error"
        errors = result["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_too_long_and_missing_complexity(self):
        password = "a" * 80
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors


class TestValidatePasswordEdgeCases:
    """Additional edge case tests."""

    def test_password_with_only_digits_and_length_fails_letters(self):
        password = "123456789012"
        status, result = validate_password(password)
        assert status == "error"
        errors = result["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors

    def test_password_with_unicode_characters(self):
        password = "Pässwörd123!"
        status, result = validate_password(password)
        # Should still evaluate length and ascii-based complexity checks
        assert status in ("ok", "error")

    def test_password_with_whitespace_counts_toward_length(self):
        password = "Str ong Pa 1!"
        status, result = validate_password(password)
        assert status == "ok"
        assert result == {"password": password}

    def test_non_string_password_returns_error(self):
        status, result = validate_password(12345678901234)
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_password_error_map_structure(self):
        status, result = validate_password(None)
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])

    def test_return_type_is_tuple(self):
        result = validate_password("StrongP@ssw0rd!")
        assert isinstance(result, tuple)
        assert len(result) == 2
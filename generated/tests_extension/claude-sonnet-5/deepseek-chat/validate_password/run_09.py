import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful password validation."""

    def test_strong_password_returns_ok(self):
        result = validate_password("StrongP@ssw0rd!")
        assert result == ("ok", {"password": "StrongP@ssw0rd!"})

    def test_minimum_length_valid_password(self):
        password = "Abcdefghij1!"  # exactly 12 characters
        assert len(password) == 12
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_maximum_length_valid_password(self):
        password = "A" + "a" * 69 + "1!"  # exactly 72 characters
        assert len(password) == 72
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_digit_only_complexity(self):
        password = "Abcdefghijk1"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_with_punctuation_only_complexity(self):
        password = "Abcdefghijk!"
        result = validate_password(password)
        assert result == ("ok", {"password": password})

    def test_password_unmodified_on_success(self):
        password = "MySecureP@ss123"
        status, data = validate_password(password)
        assert status == "ok"
        assert data["password"] is password or data["password"] == password

    @pytest.mark.parametrize("punct_char", ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"])
    def test_various_punctuation_characters_pass(self, punct_char):
        password = f"Abcdefghijk{punct_char}"
        result = validate_password(password)
        assert result[0] == "ok"

    @pytest.mark.parametrize("digit", ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"])
    def test_various_digit_characters_pass(self, digit):
        password = f"Abcdefghijk{digit}"
        result = validate_password(password)
        assert result[0] == "ok"


class TestValidatePasswordMissing:
    """Tests for missing or None password."""

    def test_none_password_returns_error(self):
        result = validate_password(None)
        assert result == ("error", {"password": ["can't be blank"]})

    def test_none_password_error_status(self):
        status, _ = validate_password(None)
        assert status == "error"

    def test_none_password_single_error_message(self):
        _, error_map = validate_password(None)
        assert error_map["password"] == ["can't be blank"]
        assert len(error_map["password"]) == 1


class TestValidatePasswordLength:
    """Tests for length validation."""

    def test_too_short_password(self):
        result = validate_password("Short1!")
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_empty_string_password(self):
        result = validate_password("")
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_eleven_character_password_fails(self):
        password = "Abcdefghij1"  # 11 characters
        assert len(password) == 11
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_too_long_password(self):
        password = "A" + "a" * 70 + "1!"  # 73 characters
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    def test_seventy_three_character_password_fails(self):
        password = "Aa1!" * 18 + "X"  # 73 characters
        assert len(password) == 73
        result = validate_password(password)
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    def test_length_error_excludes_other_length_error(self):
        """A too-short password should not also report too-long error."""
        result = validate_password("Short1!")
        assert "should be at most 72 character(s)" not in result[1]["password"]

    def test_length_error_for_long_password_excludes_short_error(self):
        password = "A" + "a" * 70 + "1!"
        result = validate_password(password)
        assert "should be at least 12 character(s)" not in result[1]["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity validation."""

    def test_missing_lowercase(self):
        password = "ABCDEFGHIJK1"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_missing_uppercase(self):
        password = "abcdefghijk1"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]

    def test_missing_digit_and_punctuation(self):
        password = "abcdefghijkA"
        result = validate_password(password)
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_weak_password_example_from_spec(self):
        result = validate_password("weakpassword")
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors

    def test_all_lowercase_only(self):
        password = "alllowercase"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_uppercase_only(self):
        password = "ALLUPPERCASE"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_digits_only(self):
        password = "123456789012"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors


class TestValidatePasswordMultipleErrors:
    """Tests for multiple simultaneous validation failures."""

    def test_short_and_no_uppercase(self):
        password = "short1!"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors

    def test_all_errors_at_once(self):
        password = "short"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_only_digits_too_short(self):
        password = "12345"
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" not in errors

    def test_error_count_matches_number_of_failures(self):
        password = "abc"  # too short, no upper, no digit/punct
        result = validate_password(password)
        errors = result[1]["password"]
        assert len(errors) == 3


class TestValidatePasswordReturnStructure:
    """Tests verifying the structure of return values."""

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

    def test_error_map_has_password_key(self):
        _, error_map = validate_password(None)
        assert "password" in error_map

    def test_error_map_values_are_lists(self):
        _, error_map = validate_password("weak")
        assert isinstance(error_map["password"], list)

    def test_error_map_list_items_are_strings(self):
        _, error_map = validate_password("weak")
        for msg in error_map["password"]:
            assert isinstance(msg, str)

    def test_success_data_has_password_key(self):
        _, data = validate_password("StrongP@ssw0rd!")
        assert "password" in data

    def test_success_data_password_is_string(self):
        _, data = validate_password("StrongP@ssw0rd!")
        assert isinstance(data["password"], str)


class TestValidatePasswordEdgeCases:
    """Additional edge cases."""

    def test_password_with_special_unicode_characters(self):
        password = "Password123ü" * 1  # includes unicode but has digit and case
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_with_spaces(self):
        password = "Valid Pass1!"
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_with_only_whitespace(self):
        password = " " * 12
        result = validate_password(password)
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_password_exactly_at_boundary_with_complexity(self):
        password = "Aa1!AAAAAAAA"  # 12 chars, has all requirements
        assert len(password) == 12
        result = validate_password(password)
        assert result[0] == "ok"

    def test_password_with_non_ascii_letters_still_requires_complexity(self):
        password = "ÄÖÜäöü123456"
        result = validate_password(password)
        # Regex [a-z] and [A-Z] won't match non-ASCII, so should fail
        assert result[0] == "error"

    def test_password_all_special_characters_and_length_valid(self):
        password = "!@#$%^&*_012Aa"
        result = validate_password(password)
        assert result[0] == "ok"

    def test_repeated_calls_are_deterministic(self):
        password = "StrongP@ssw0rd!"
        result1 = validate_password(password)
        result2 = validate_password(password)
        assert result1 == result2

    def test_password_not_mutated(self):
        password = "StrongP@ssw0rd!"
        original = password
        validate_password(password)
        assert password == original
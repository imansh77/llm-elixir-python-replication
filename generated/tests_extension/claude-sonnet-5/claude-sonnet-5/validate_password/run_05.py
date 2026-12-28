"""Comprehensive pytest test cases for validate_password implementation."""

import pytest

from implementation import validate_password


class TestValidatePasswordMissing:
    """Tests covering missing or None password inputs."""

    def test_none_password_returns_error(self):
        # Arrange
        password = None

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_empty_string_password_returns_error(self):
        # Arrange
        password = ""

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_integer_password_returns_error(self):
        # Arrange
        password = 12345678901234

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_non_string_list_password_returns_error(self):
        # Arrange
        password = ["StrongP@ssw0rd!"]

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}


class TestValidatePasswordLength:
    """Tests covering password length constraints."""

    def test_password_shorter_than_12_chars_returns_length_error(self):
        # Arrange
        password = "Short1!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_11_chars_fails_length(self):
        # Arrange
        password = "Abcdefg1234"  # 11 chars
        assert len(password) == 11

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_12_chars_passes_length(self):
        # Arrange
        password = "Abcdefgh123!"  # 12 chars, has lower, upper, digit/punct
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_72_chars_passes_length(self):
        # Arrange
        password = "A" + "a" * 69 + "1!"  # 72 chars total
        assert len(password) == 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_longer_than_72_chars_returns_length_error(self):
        # Arrange
        password = "A" + "a" * 75 + "1!"  # 78 chars total

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]

    def test_password_exactly_73_chars_fails_length(self):
        # Arrange
        password = "Aa1!" + "b" * 69  # 73 chars total
        assert len(password) == 73

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests covering character complexity requirements."""

    def test_password_missing_lowercase_returns_error(self):
        # Arrange
        password = "STRONGP@SSW0RD!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_password_missing_uppercase_returns_error(self):
        # Arrange
        password = "strongp@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_password_missing_digit_or_punctuation_returns_error(self):
        # Arrange
        password = "StrongPasswordOnly"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_only_lowercase_and_length_ok_multiple_errors(self):
        # Arrange
        password = "onlylowercase"  # 13 chars, valid length, no upper/digit

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_password_with_digit_satisfies_digit_or_punct_requirement(self):
        # Arrange
        password = "Abcdefghij12"  # has upper, lower, digit

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_punctuation_satisfies_digit_or_punct_requirement(self):
        # Arrange
        password = "Abcdefghij!@"  # has upper, lower, punctuation

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize(
        "special_char",
        ["!", "?", "@", "#", "$", "%", "^", "&", "*", "_"],
    )
    def test_various_punctuation_characters_satisfy_requirement(self, special_char):
        # Arrange
        password = f"Abcdefghijk{special_char}"  # 12 chars total

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    @pytest.mark.parametrize("digit", list("0123456789"))
    def test_various_digit_characters_satisfy_requirement(self, digit):
        # Arrange
        password = f"Abcdefghijk{digit}"  # 12 chars total

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMultipleErrors:
    """Tests covering combinations of multiple validation failures."""

    def test_weak_password_no_upper_no_digit_returns_both_errors(self):
        # Arrange
        password = "weakpassword"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result == {
            "password": [
                "at least one upper case character",
                "at least one digit or punctuation character",
            ]
        }

    def test_short_password_with_missing_complexity_returns_all_errors(self):
        # Arrange
        password = "abc"  # too short, no upper, no digit/punct

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_all_uppercase_short_password_returns_multiple_errors(self):
        # Arrange
        password = "ABC"  # too short, no lower, no digit/punct

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one upper case character" not in result["password"]

    def test_all_digits_short_password_returns_multiple_errors(self):
        # Arrange
        password = "123456"  # too short, no lower, no upper

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be at least 12 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]


class TestValidatePasswordSuccess:
    """Tests covering successful password validation scenarios."""

    def test_strong_password_returns_ok(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_value_is_unmodified_on_success(self):
        # Arrange
        password = "MySecureP@ss1"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    def test_minimal_valid_password(self):
        # Arrange
        password = "Aa1!Aa1!Aa1!"  # 12 chars, all requirements met

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_long_valid_password_within_max_length(self):
        # Arrange
        password = "A" * 30 + "a" * 30 + "1" * 12  # 72 chars total
        assert len(password) == 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordReturnType:
    """Tests verifying the structural correctness of the return value."""

    def test_return_value_is_tuple(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        result = validate_password(password)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_return_status_is_ok_string(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, _ = validate_password(password)

        # Assert
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_return_status_is_error_string(self):
        # Arrange
        password = None

        # Act
        status, _ = validate_password(password)

        # Assert
        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_has_password_key_with_list_value(self):
        # Arrange
        password = "short"

        # Act
        _, error_map = validate_password(password)

        # Assert
        assert "password" in error_map
        assert isinstance(error_map["password"], list)
        assert all(isinstance(msg, str) for msg in error_map["password"])

    def test_success_map_has_password_key_with_string_value(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        _, success_map = validate_password(password)

        # Assert
        assert "password" in success_map
        assert isinstance(success_map["password"], str)
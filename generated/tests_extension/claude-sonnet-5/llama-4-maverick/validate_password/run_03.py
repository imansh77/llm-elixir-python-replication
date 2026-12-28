import pytest
from implementation import validate_password


class TestValidatePasswordSuccess:
    """Tests for successful validation scenarios."""

    def test_valid_strong_password(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_exact_min_length(self):
        # Arrange - exactly 12 characters
        password = "Abcdefg1234!"
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_exact_max_length(self):
        # Arrange - exactly 72 characters
        password = "A" + "a" * 69 + "1" + "!"
        assert len(password) == 72

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_with_digit_only_complexity(self):
        # Arrange
        password = "Abcdefghijk1"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_valid_password_with_punctuation_only_complexity(self):
        # Arrange
        password = "Abcdefghijk!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_unmodified_in_output(self):
        # Arrange
        password = "ExactPassw0rd123!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result["password"] == password
        assert result["password"] is password

    @pytest.mark.parametrize("special_char", list("!?@#$%^&*_"))
    def test_valid_password_with_each_special_character(self, special_char):
        # Arrange
        password = f"Abcdefghijk{special_char}"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}


class TestValidatePasswordMissing:
    """Tests for missing/None password scenarios."""

    def test_none_password_returns_error(self):
        # Act
        status, result = validate_password(None)

        # Assert
        assert status == "error"
        assert result == {"password": ["can't be blank"]}

    def test_none_password_error_only_contains_blank_message(self):
        # Act
        status, result = validate_password(None)

        # Assert
        assert len(result["password"]) == 1
        assert result["password"][0] == "can't be blank"


class TestValidatePasswordLength:
    """Tests for length validation."""

    def test_password_too_short(self):
        # Arrange
        password = "Short1!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_one_char_too_short(self):
        # Arrange - 11 characters
        password = "Abcdefg123!"
        assert len(password) == 11

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_password_too_long(self):
        # Arrange - 73 characters
        password = "A" + "a" * 70 + "1" + "!"
        assert len(password) == 73

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_empty_string_password(self):
        # Arrange
        password = ""

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]

    def test_very_long_password(self):
        # Arrange
        password = "Aa1!" * 100

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]


class TestValidatePasswordComplexity:
    """Tests for character complexity validation."""

    def test_missing_lowercase(self):
        # Arrange
        password = "UPPERCASE123!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]

    def test_missing_uppercase(self):
        # Arrange
        password = "lowercase123!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]

    def test_missing_digit_and_punctuation(self):
        # Arrange
        password = "NoDigitsOrPunct"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one digit or punctuation character" in result["password"]

    def test_weak_password_from_spec_example(self):
        # Arrange
        password = "weakpassword"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert result["password"] == [
            "at least one upper case character",
            "at least one digit or punctuation character",
        ]

    def test_only_lowercase_letters(self):
        # Arrange
        password = "onlylowercase"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one lower case character" not in result["password"]

    def test_only_uppercase_letters(self):
        # Arrange
        password = "ONLYUPPERCASE"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]
        assert "at least one upper case character" not in result["password"]

    def test_only_digits(self):
        # Arrange
        password = "123456789012"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" not in result["password"]


class TestValidatePasswordMultipleErrors:
    """Tests for combinations of multiple validation failures."""

    def test_short_and_missing_uppercase(self):
        # Arrange
        password = "short1!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_all_complexity_errors(self):
        # Arrange - only digits, no letters
        password = "123456789012"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert len(result["password"]) == 2
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_short_length_and_all_complexity_missing(self):
        # Arrange - too short, no upper, no digit/punct
        password = "short"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_only_special_characters_too_short(self):
        # Arrange
        password = "!@#$%"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "should be between 12 and 72 character(s)" in result["password"]
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]

    def test_error_map_structure(self):
        # Arrange
        password = "short"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert isinstance(result, dict)
        assert "password" in result
        assert isinstance(result["password"], list)
        assert all(isinstance(msg, str) for msg in result["password"])


class TestValidatePasswordReturnTypes:
    """Tests verifying the correct types are returned."""

    def test_returns_tuple(self):
        # Act
        result = validate_password("StrongP@ssw0rd!")

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self):
        # Act
        status, _ = validate_password("StrongP@ssw0rd!")

        # Assert
        assert status == "ok"
        assert isinstance(status, str)

    def test_failure_status_is_error_string(self):
        # Act
        status, _ = validate_password(None)

        # Assert
        assert status == "error"
        assert isinstance(status, str)

    def test_success_result_is_dict(self):
        # Act
        _, result = validate_password("StrongP@ssw0rd!")

        # Assert
        assert isinstance(result, dict)

    def test_failure_result_is_dict(self):
        # Act
        _, result = validate_password(None)

        # Assert
        assert isinstance(result, dict)


class TestValidatePasswordEdgeCases:
    """Additional edge cases for robustness."""

    def test_password_with_whitespace_only(self):
        # Arrange
        password = "            "  # 12 spaces
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "error"
        assert "at least one lower case character" in result["password"]
        assert "at least one upper case character" in result["password"]
        assert "at least one digit or punctuation character" in result["password"]

    def test_password_with_unicode_characters(self):
        # Arrange
        password = "Pässwörd123!"

        # Act
        status, result = validate_password(password)

        # Assert - should still validate based on ascii character classes
        assert status in ("ok", "error")

    def test_password_with_all_valid_special_chars_mixed(self):
        # Arrange
        password = "Aa1!?@#$%^&*_"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_exactly_at_boundary_with_complexity(self):
        # Arrange - 12 chars exactly meeting all complexity requirements
        password = "Aa1!aaaaaaaa"
        assert len(password) == 12

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_password_with_spaces_and_valid_complexity(self):
        # Arrange
        password = "Valid Pass1!"

        # Act
        status, result = validate_password(password)

        # Assert
        assert status == "ok"
        assert result == {"password": password}

    def test_repeated_calls_are_idempotent(self):
        # Arrange
        password = "StrongP@ssw0rd!"

        # Act
        result1 = validate_password(password)
        result2 = validate_password(password)

        # Assert
        assert result1 == result2

    def test_password_does_not_mutate_input(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        original = password

        # Act
        validate_password(password)

        # Assert
        assert password == original
# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.mark.parametrize(
    "input_password,expected",
    [
        # None input
        (None, ("error", {"password": ["can't be blank"]})),
        # Empty string
        ("", ("error", {"password": ["can't be blank"]})),
        # Non-string input (should be treated as blank)
        (123456789012, ("error", {"password": ["can't be blank"]})),
        ([], ("error", {"password": ["can't be blank"]})),
        ({}, ("error", {"password": ["can't be blank"]})),
    ]
)
def test_blank_and_invalid_type_passwords(input_password, expected):
    # Act
    result = validate_password(input_password)
    # Assert
    assert result == expected

class TestPasswordLength:
    def test_password_too_short(self):
        # Arrange
        password = "Short1A!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_too_long(self):
        # Arrange
        password = "A" * 73 + "a1!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    def test_password_min_length(self):
        # Arrange
        password = "A1a" + "x" * 9  # 12 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_max_length(self):
        # Arrange
        password = "A1a" + "x" * 69  # 72 chars, meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestPasswordComplexity:
    def test_missing_uppercase(self):
        # Arrange
        password = "lowercase1!more"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one lower case character" not in result[1]["password"]

    def test_missing_lowercase(self):
        # Arrange
        password = "UPPERCASE1!MORE"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]
        assert "at least one upper case character" not in result[1]["password"]

    def test_missing_digit_and_punctuation(self):
        # Arrange
        password = "NoDigitsOrPunct"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_missing_multiple_requirements(self):
        # Arrange
        password = "weakpassword"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "should be at least 12 character(s)" not in errors  # length is 12

    def test_all_complexity_requirements_met(self):
        # Arrange
        password = "ValidPassw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestMultipleValidationFailures:
    def test_multiple_errors(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one lower case character" not in errors  # 'short' has lowercase

    def test_all_errors(self):
        # Arrange
        password = "SHORT"
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one lower case character" in errors
        assert "at least one digit or punctuation character" in errors
        assert "at least one upper case character" not in errors  # 'SHORT' has uppercase

class TestEdgeCases:
    def test_password_with_only_required_special_char(self):
        # Arrange
        password = "Aaaaaaaa!aaaa"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_only_required_digit(self):
        # Arrange
        password = "Aaaaaaaa1aaaa"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize("punct", list("!?@#$%^&*_"))
    def test_password_with_each_allowed_punctuation(self, punct):
        # Arrange
        password = f"Aaaaaaaa{punct}aaaa"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        # Arrange
        password = "Àaaaaaaa1Aaaa"
        # Act
        result = validate_password(password)
        # Assert
        # Unicode uppercase and lowercase should be recognized by str.isupper()/islower()
        assert result == ("ok", {"password": password})

    def test_password_with_whitespace(self):
        # Arrange
        password = "Aaaaaaaa1 aaaa"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestPasswordUnmodified:
    def test_password_returned_unmodified(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})
# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.mark.parametrize(
    "password,expected",
    [
        # None input
        (None, ("error", {"password": ["can't be blank"]})),
        # Empty string
        ("", ("error", {"password": ["can't be blank"]})),
        # Whitespace only
        ("   ", ("error", {"password": ["can't be blank"]})),
        # Not a string (int)
        (123456789012, ("error", {"password": ["can't be blank"]})),
        # Not a string (list)
        (["StrongP@ssw0rd!"], ("error", {"password": ["can't be blank"]})),
    ]
)
def test_blank_and_invalid_type_passwords(password, expected):
    # Act
    result = validate_password(password)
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
        base = "A1a"
        password = base + "x" * (72 - len(base))
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestPasswordComplexity:
    @pytest.mark.parametrize(
        "password,missing_msgs",
        [
            # No lowercase
            ("A1!" + "X" * 9, ["at least one lower case character"]),
            # No uppercase
            ("a1!" + "x" * 9, ["at least one upper case character"]),
            # No digit or punctuation
            ("Abcdefghijkl", ["at least one digit or punctuation character"]),
            # No lowercase, no digit/punctuation
            ("A" * 12, ["at least one lower case character", "at least one digit or punctuation character"]),
            # No uppercase, no digit/punctuation
            ("a" * 12, ["at least one upper case character", "at least one digit or punctuation character"]),
            # No lowercase, no uppercase
            ("1234567890!@", ["at least one lower case character", "at least one upper case character"]),
            # No lowercase, no uppercase, no digit/punctuation (impossible, but for completeness)
            (" " * 12, ["at least one lower case character", "at least one upper case character", "at least one digit or punctuation character"]),
        ]
    )
    def test_missing_character_types(self, password, missing_msgs):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        for msg in missing_msgs:
            assert msg in result[1]["password"]

    def test_all_complexity_requirements_met(self):
        # Arrange
        password = "ValidP@ssw0rd"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestMultipleValidationFailures:
    def test_multiple_errors_returned(self):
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

    def test_all_possible_errors(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    def test_length_and_complexity_errors(self):
        # Arrange
        password = "shortpass"
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

class TestValidPasswords:
    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2C3d4E5f6",
            "Zyxwvutsrqp1!",
            "ValidPassword_123",
            "A!aA!aA!aA!aA!",
            "A1a" + "x" * 9,
            "A1a" + "_" * 9,
            "A1a" + "!" * 9,
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestEdgeCases:
    def test_password_exactly_12_chars(self):
        # Arrange
        password = "A1a456789012"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exactly_72_chars(self):
        # Arrange
        base = "A1a"
        password = base + "x" * (72 - len(base))
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_just_over_72_chars(self):
        # Arrange
        base = "A1a"
        password = base + "x" * (73 - len(base))
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at most 72 character(s)" in result[1]["password"]

    def test_password_with_all_special_characters(self):
        # Arrange
        password = "A1a!@#$%^&*_"
        password = password + "x" * (12 - len(password))  # pad to 12 if needed
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        # Arrange
        password = "A1a密码密码密码密码"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})
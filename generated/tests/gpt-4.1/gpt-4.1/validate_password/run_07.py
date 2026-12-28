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
        password = "A1a" + "x" * 9  # 12 chars, valid
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1]["password"] == password

    def test_password_max_length(self):
        # Arrange
        password = "A1a" + "x" * 69  # 72 chars, valid
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1]["password"] == password

class TestPasswordComplexity:
    @pytest.mark.parametrize(
        "password,missing_msgs",
        [
            # No lowercase
            ("A" * 12 + "1!", ["at least one lower case character"]),
            # No uppercase
            ("a" * 12 + "1!", ["at least one upper case character"]),
            # No digit or punctuation
            ("Abcdefghijkl", ["at least one digit or punctuation character"]),
            # No lowercase, no digit/punctuation
            ("A" * 12, ["at least one lower case character", "at least one digit or punctuation character"]),
            # No uppercase, no digit/punctuation
            ("a" * 12, ["at least one upper case character", "at least one digit or punctuation character"]),
            # No lowercase, no uppercase
            ("1234567890!@", ["at least one lower case character", "at least one upper case character"]),
        ]
    )
    def test_missing_complexity_requirements(self, password, missing_msgs):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        for msg in missing_msgs:
            assert msg in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "Abcdefghij1!",  # 12 chars, all requirements
            "StrongP@ssw0rd!",
            "A1a" + "x" * 9,  # 12 chars, all requirements
            "Zz9!zZ9!zZ9!",   # 12 chars, all requirements
            "A" * 36 + "a" * 35 + "1",  # 72 chars, all requirements
            "Password123!",   # 13 chars, all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

class TestMultipleValidationFailures:
    def test_multiple_errors_returned(self):
        # Arrange
        password = "short"  # too short, no uppercase, no digit/punct
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_possible_errors(self):
        # Arrange
        password = ""  # blank triggers only "can't be blank"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    def test_too_long_and_missing_complexity(self):
        # Arrange
        password = "a" * 73  # too long, no uppercase, no digit/punct
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be at most 72 character(s)" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

class TestEdgeCases:
    def test_password_with_only_required_special_char(self):
        # Arrange
        password = "A" * 11 + "!"  # 12 chars, has upper, special, but no lower
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_with_underscore(self):
        # Arrange
        password = "A" * 11 + "_"  # 12 chars, has upper, special, but no lower
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_with_digit_and_punctuation(self):
        # Arrange
        password = "A" * 10 + "1!"  # 12 chars, has upper, digit, punct, but no lower
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]

    def test_password_with_all_required_types_and_edge_length(self):
        # Arrange
        password = "A1a" + "x" * 9  # 12 chars, all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})
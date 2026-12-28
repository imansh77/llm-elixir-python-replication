# test_validate_password.py

import pytest
from implementation import validate_password

@pytest.mark.parametrize(
    "input_value,expected",
    [
        (None, ("error", {"password": ["can't be blank"]})),
        ("", ("error", {"password": ["can't be blank"]})),
        ([], ("error", {"password": ["can't be blank"]})),
        ({}, ("error", {"password": ["can't be blank"]})),
        (123456789012, ("error", {"password": ["can't be blank"]})),
    ]
)
def test_password_blank_or_invalid_type(input_value, expected):
    # Arrange/Act
    result = validate_password(input_value)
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
        assert "should be at least 12 character(s)" in result[1]["password"]

    def test_password_min_length(self):
        # Arrange
        password = "Abcdefg123!@"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1]["password"] == password

    def test_password_max_length(self):
        # Arrange
        password = "A" * 70 + "a1"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "ok"
        assert result[1]["password"] == password


class TestPasswordComplexity:
    @pytest.mark.parametrize(
        "password,missing_msgs",
        [
            ("alllowercasepassword", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("ALLUPPERCASEPASSWORD", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            ("NoDigitsOrPuncts", [
                "at least one digit or punctuation character"
            ]),
            ("nouppercase123!", [
                "at least one upper case character"
            ]),
            ("NOLOWERCASE123!", [
                "at least one lower case character"
            ]),
            ("NoDigitsOrPuncts", [
                "at least one digit or punctuation character"
            ]),
            ("NoLowercase123!", [
                "at least one lower case character"
            ]),
            ("NoUppercase123!", [
                "at least one upper case character"
            ]),
        ]
    )
    def test_missing_complexity(self, password, missing_msgs):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        for msg in missing_msgs:
            assert msg in result[1]["password"]

    def test_missing_multiple_complexity_and_length(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one digit or punctuation character" in result[1]["password"]

    def test_all_complexity_requirements_met(self):
        # Arrange
        password = "ValidPass123!"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5F6!",
            "Zyxwvutsrqp1!",
            "Password1234!",
            "Qwerty!2345Asd"
        ]
    )
    def test_various_valid_passwords(self, password):
        # Arrange/Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})


class TestMultipleErrors:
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

    def test_all_errors_for_blank(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})

    def test_all_errors_for_none(self):
        # Arrange
        password = None
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("error", {"password": ["can't be blank"]})


class TestPasswordUnmodified:
    def test_password_returned_unmodified(self):
        # Arrange
        password = "StrongP@ssw0rd!"
        # Act
        result = validate_password(password)
        # Assert
        assert result[1]["password"] == password
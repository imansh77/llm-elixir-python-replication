# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "input_password,expected",
        [
            (None, ("error", {"password": ["can't be blank"]})),
            ("", ("error", {"password": ["can't be blank"]})),
        ]
    )
    def test_blank_password(self, input_password, expected):
        # Arrange & Act
        result = validate_password(input_password)
        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        "input_password,expected_errors",
        [
            ("shortA1!", ["should be at least 12 character(s)"]),
            ("a" * 73 + "A1!", ["should be at least 12 character(s)"]),
        ]
    )
    def test_password_length_constraints(self, input_password, expected_errors):
        # Arrange & Act
        result = validate_password(input_password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s)" in result[1]["password"]

    @pytest.mark.parametrize(
        "input_password,expected_errors",
        [
            # No lowercase
            ("A" * 12 + "1!", ["at least one lower case character"]),
            # No uppercase
            ("a" * 12 + "1!", ["at least one upper case character"]),
            # No digit or punctuation
            ("Abcdefghijkl", ["at least one digit or punctuation character"]),
        ]
    )
    def test_missing_character_types(self, input_password, expected_errors):
        # Arrange & Act
        result = validate_password(input_password)
        # Assert
        assert result[0] == "error"
        for error in expected_errors:
            assert error in result[1]["password"]

    def test_multiple_validation_failures(self):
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

    def test_multiple_character_type_failures(self):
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

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1bcdefghijk!",
            "ValidPassword123",
            "Abcdefghij1!",
            "A" * 11 + "a1!",  # 14 chars, meets all requirements
            "aA1!" + "b" * 8,  # 12 chars, meets all requirements
            "Zyxwvutsrqp1",    # 12 chars, meets all requirements
            "A" * 36 + "a1!" + "b" * 33,  # 72 chars, meets all requirements
        ]
    )
    def test_valid_passwords(self, password):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_exactly_12_and_72_characters(self):
        # Arrange
        pw_12 = "A1bcdefghijk"  # 12 chars, meets all requirements
        pw_72 = "A1" + "b" * 69  # 72 chars, meets all requirements
        # Act
        result_12 = validate_password(pw_12)
        result_72 = validate_password(pw_72)
        # Assert
        assert result_12 == ("ok", {"password": pw_12})
        assert result_72 == ("ok", {"password": pw_72})

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("abcdefghijklm", ["at least one upper case character", "at least one digit or punctuation character"]),
            ("ABCDEFGHIJKLM", ["at least one lower case character", "at least one digit or punctuation character"]),
            ("123456789012", ["at least one lower case character", "at least one upper case character"]),
            ("!@#$%^&*()_+!", ["at least one lower case character", "at least one upper case character"]),
        ]
    )
    def test_multiple_missing_character_types(self, password, expected_errors):
        # Arrange & Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        for error in expected_errors:
            assert error in result[1]["password"]

    def test_password_with_all_required_types_and_edge_punctuation(self):
        # Arrange
        password = "aA!234567890"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_unicode_characters(self):
        # Arrange
        password = "A1bcdefghijkλμν"  # Contains Greek letters, but also meets all requirements
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_password_with_only_spaces(self):
        # Arrange
        password = " " * 12
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "at least one lower case character" in result[1]["password"]
        assert "at least one upper case character" in result[1]["password"]
        assert "at least one digit or punctuation character" in result[1]["password"]
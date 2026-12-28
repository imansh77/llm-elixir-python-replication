# test_validate_password.py

import pytest
from implementation import validate_password

class TestValidatePassword:
    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            (None, ["can't be blank"]),
            ("", [
                "should be at least 12 character(s) and at most 72",
                "at least one lower case character",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
        ]
    )
    def test_blank_and_none_password(self, password, expected_errors):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        for err in expected_errors:
            assert err in result[1]["password"]

    @pytest.mark.parametrize(
        "password,expected_errors",
        [
            ("short", [
                "should be at least 12 character(s) and at most 72",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("alllowercasepw", [
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
            ("ALLUPPERCASEPW", [
                "at least one lower case character",
                "at least one digit or punctuation character"
            ]),
            ("NoDigitsOrPunct", [
                "at least one digit or punctuation character"
            ]),
            ("nouppercase123", [
                "at least one upper case character"
            ]),
            ("NOLOWERCASE123", [
                "at least one lower case character"
            ]),
            ("NoDigitsOrPunct!", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct!") else None,
            ("NoDigitsOrPunct@", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct@") else None,
            ("NoDigitsOrPunct#", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct#") else None,
            ("NoDigitsOrPunct$", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct$") else None,
            ("NoDigitsOrPunct%", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct%") else None,
            ("NoDigitsOrPunct^", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct^") else None,
            ("NoDigitsOrPunct&", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct&") else None,
            ("NoDigitsOrPunct*", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct*") else None,
            ("NoDigitsOrPunct_", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct_") else None,
            ("NoDigitsOrPunct0", [
                "at least one digit or punctuation character"
            ]) if not any(c.isdigit() for c in "NoDigitsOrPunct0") else None,
            ("toolong" * 11, [
                "should be at least 12 character(s) and at most 72",
                "at least one upper case character",
                "at least one digit or punctuation character"
            ]),
        ]
    )
    def test_invalid_passwords(self, password, expected_errors):
        if password is None:
            pytest.skip("Already tested in blank/none test")
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "password" in result[1]
        for err in expected_errors:
            assert err in result[1]["password"]

    @pytest.mark.parametrize(
        "password",
        [
            "StrongP@ssw0rd!",
            "A1b2c3d4e5f6",
            "ValidPassword123!",
            "Another$trongPassw0rd",
            "UPPERlower1234",
            "aB1!aB1!aB1!",
            "Zyxwvutsrqp1!",
            "LongEnoughPasswordWith1UpperAnd1lowerAnd1Digit!",
            "A" * 11 + "a1!",
            "a" * 11 + "A1!",
            "A1b2c3d4e5f6g7h8i9j0k!@#",
            "Abcdefghijk1!",
            "Abcdefghijklmnopqrstuvwxyz1234567890!@#ABCDEF"
        ]
    )
    def test_valid_passwords(self, password):
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_multiple_errors_returned(self):
        # Arrange
        password = "short"
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_all_errors_for_empty_string(self):
        # Arrange
        password = ""
        # Act
        result = validate_password(password)
        # Assert
        errors = result[1]["password"]
        assert "should be at least 12 character(s) and at most 72" in errors
        assert "at least one lower case character" in errors
        assert "at least one upper case character" in errors
        assert "at least one digit or punctuation character" in errors

    def test_maximum_length_password(self):
        # Arrange
        password = "A" * 71 + "a1"
        # Act
        result = validate_password(password)
        # Assert
        assert result == ("ok", {"password": password})

    def test_too_long_password(self):
        # Arrange
        password = "A" * 73
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert "should be at least 12 character(s) and at most 72" in result[1]["password"]

    @pytest.mark.parametrize(
        "password,missing_message",
        [
            ("A" * 12, "at least one lower case character"),
            ("a" * 12, "at least one upper case character"),
            ("A" * 11 + "a", "should be at least 12 character(s) and at most 72"),
            ("A" * 12 + "a", "at least one digit or punctuation character"),
        ]
    )
    def test_specific_missing_character_types(self, password, missing_message):
        # Act
        result = validate_password(password)
        # Assert
        assert result[0] == "error"
        assert missing_message in result[1]["password"]
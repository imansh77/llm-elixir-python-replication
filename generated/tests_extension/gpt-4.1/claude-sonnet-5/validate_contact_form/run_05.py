# test_validate_contact_form.py

import pytest
from implementation import validate_contact_form

@pytest.fixture
def valid_form_data():
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }

class TestValidateContactForm:
    def test_valid_input_returns_ok_and_original_data(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data

    @pytest.mark.parametrize(
        "missing_field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_missing_required_fields(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors[missing_field] == expected_error
        # Only privacy should be valid
        assert "privacy" not in errors

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "", "Bitte gib deinen Vornamen ein"),
            ("last_name", "   ", "Bitte gib deinen Nachnamen ein"),
            ("email", "\t", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", " ", "Bitte gib einen Betreff ein"),
            ("message", "\n", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_required_fields(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = blank_value
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "email_value",
        [
            "notanemail",
            "foo@bar",
            "foo@bar.",
            "foo@.com",
            "foo@bar,com",
            "foo bar@baz.com",
            "foo@bar@baz.com",
            "foo@bar..com",
            "foo@bar.c",
            "foo@bar.123",
            "foo@bar .com",
            "foo@ bar.com",
            "foo@bar.com ",
            " foo@bar.com",
        ]
    )
    def test_invalid_email_format(self, valid_form_data, email_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email_value
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        # Should not show the invalid email format error

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "",
            "false",
            "False",
            "TRUE",
            "True",
            "yes",
            "1",
            "0",
            None,
            "tru",  # almost "true"
            " true",  # leading space
            "true ",  # trailing space
        ]
    )
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_privacy_field(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop("privacy")
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # No error for other fields
        assert "last_name" not in errors
        assert "subject" not in errors
        assert "message" not in errors

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["unexpected"] = "should be ignored"
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data

    def test_all_fields_missing(self):
        # Arrange
        input_data = {}
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_fields_with_non_string_values_are_treated_as_blank(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = None
        input_data["last_name"] = 123
        input_data["email"] = ["foo@bar.com"]
        input_data["subject"] = {"text": "Betreff"}
        input_data["message"] = True
        # Act
        result, errors = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
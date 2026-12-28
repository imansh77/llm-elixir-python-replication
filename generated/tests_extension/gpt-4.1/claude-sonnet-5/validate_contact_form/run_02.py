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
        # Act
        result = validate_contact_form(valid_form_data)
        # Assert
        assert result == ("ok", valid_form_data)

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
        data = valid_form_data.copy()
        data.pop(missing_field)
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[missing_field] == expected_error
        # Other fields should not be in errors
        for field in errors:
            assert field == missing_field or field == "privacy"

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "", "Bitte gib deinen Vornamen ein"),
            ("last_name", "   ", "Bitte gib deinen Nachnamen ein"),
            ("email", " ", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "\t", "Bitte gib einen Betreff ein"),
            ("message", "\n", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_required_fields(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data[field] = blank_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "invalid_email",
        [
            "notanemail",
            "foo@bar",           # missing TLD
            "foo@.com",          # missing domain
            "foo@bar.",          # trailing dot
            "foo@bar,com",       # comma instead of dot
            "foo bar@baz.com",   # space in local part
            "foo@baz .com",      # space in domain
            "@baz.com",          # missing local part
            "foo@baz@com",       # multiple @
            "foo@baz..com",      # double dot
        ]
    )
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = invalid_email
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "   "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        # Should not show invalid email error

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "", "false", "False", "TRUE", "True", "1", "yes", None, "tru", " true", "true "
        ]
    )
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        data = valid_form_data.copy()
        data["privacy"] = privacy_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_privacy_field(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data.pop("privacy")
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["first_name"] = ""
        data["email"] = "notanemail"
        data["privacy"] = "false"
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # No error for other fields
        assert "last_name" not in errors
        assert "subject" not in errors
        assert "message" not in errors

    def test_all_fields_missing(self):
        # Arrange
        data = {}
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["foo"] = "bar"
        data["another"] = "value"
        # Act
        result = validate_contact_form(data)
        # Assert
        assert result == ("ok", data)

    def test_fields_with_non_string_values_are_treated_as_blank(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["first_name"] = None
        data["last_name"] = 123
        data["email"] = []
        data["subject"] = {}
        data["message"] = False
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
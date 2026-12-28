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
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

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
    def test_missing_required_field(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors[missing_field] == expected_error
        # Privacy should not be in errors
        assert "privacy" not in errors

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "\t", "Bitte gib deinen Nachnamen ein"),
            ("email", "", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "  ", "Bitte gib einen Betreff ein"),
            ("message", "\n", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_required_field(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = blank_value
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "email_value",
        [
            "notanemail",
            "foo@bar",           # missing TLD
            "foo@.com",          # missing domain
            "foo@bar.",          # missing TLD
            "foo bar@example.com", # space in local part
            "foo@bar@baz.com",   # multiple @
            "foo@bar,com",       # comma instead of dot
            "foo@bar..com",      # double dot
            "foo@bar .com",      # space in domain
            "@example.com",      # missing local part
            "foo@",              # missing domain and TLD
            "foo@.com",          # missing domain
        ]
    )
    def test_invalid_email_format(self, valid_form_data, email_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email_value
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "", "false", "False", "TRUE", "True", "1", "yes", None, "tru", " true", "true ", "  true  "
        ]
    )
    def test_invalid_privacy_value(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_privacy_field(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop("privacy")
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # No unrelated errors
        assert "last_name" not in errors
        assert "subject" not in errors
        assert "message" not in errors

    def test_all_fields_missing(self):
        # Arrange
        input_data = {}
        # Act
        status, errors = validate_contact_form(input_data)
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
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["another"] = "value"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_fields_with_non_string_values_are_treated_as_blank(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = None
        input_data["last_name"] = 123
        input_data["email"] = ["not", "a", "string"]
        input_data["subject"] = {"key": "value"}
        input_data["message"] = False
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        # Privacy should still be valid
        assert "privacy" not in errors

    def test_email_with_leading_and_trailing_spaces_is_valid(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "  anna@example.com  "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)
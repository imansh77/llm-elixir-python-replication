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

    @pytest.mark.parametrize("missing_field", [
        "first_name", "last_name", "email", "subject", "message", "privacy"
    ])
    def test_missing_required_fields(self, valid_form_data, missing_field):
        # Arrange
        data = valid_form_data.copy()
        data.pop(missing_field)
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert missing_field in errors
        # Check correct error message
        expected_messages = {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
        assert errors[missing_field] == expected_messages[missing_field]

    @pytest.mark.parametrize("field,blank_value,error_msg", [
        ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
        ("last_name", " ", "Bitte gib deinen Nachnamen ein"),
        ("email", "\t", "Bitte gib deine E-Mail-Adresse ein"),
        ("subject", "", "Bitte gib einen Betreff ein"),
        ("message", "   ", "Bitte gib eine Nachricht ein"),
        ("privacy", " ", "Bitte bestätige die Datenschutzrichtlinie"),
    ])
    def test_blank_fields(self, valid_form_data, field, blank_value, error_msg):
        # Arrange
        data = valid_form_data.copy()
        data[field] = blank_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == error_msg

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "foo@bar",
        "foo@bar.",
        "foo@.com",
        "foo@bar,com",
        "foo bar@baz.com",
        "foo@bar@baz.com",
        "foo@bar..com",
        "foo@bar.c",
        "@bar.com",
        "foo@.com",
        "foo@bar .com",
        "foo@bar.com ",
        " foo@bar.com",
    ])
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = invalid_email
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "   "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        # Should not show regex error

    @pytest.mark.parametrize("privacy_value", [
        "True", "TRUE", "false", "False", "1", "yes", "on", "", "   ", "tru", "TRUE ", " true"
    ])
    def test_privacy_must_be_exact_true(self, valid_form_data, privacy_value):
        # Arrange
        data = valid_form_data.copy()
        data["privacy"] = privacy_value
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
        # Should not include errors for fields that are valid
        assert "last_name" not in errors
        assert "subject" not in errors
        assert "message" not in errors

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["foo"] = "bar"
        data["another"] = "value"
        # Act
        result = validate_contact_form(data)
        # Assert
        assert result == ("ok", data)

    def test_returns_original_input_on_success(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        # Act
        status, returned_data = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert returned_data is data or returned_data == data

    def test_all_fields_missing(self):
        # Arrange
        data = {}
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert set(errors.keys()) == {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_whitespace_trimmed_for_validation(self, valid_form_data):
        # Arrange
        data = {
            "first_name": " Anna ",
            "last_name": " Muster ",
            "email": " anna@example.com ",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true"
        }
        # Act
        status, returned_data = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert returned_data == data

    def test_email_with_leading_trailing_spaces_fails_regex(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = " anna@example.com "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
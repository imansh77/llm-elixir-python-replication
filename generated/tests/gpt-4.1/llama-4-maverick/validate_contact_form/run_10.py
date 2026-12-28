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
    def test_valid_data_returns_ok_and_input(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    @pytest.mark.parametrize("field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib deine E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
        ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
    ])
    def test_missing_fields_return_error(self, valid_form_data, field, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data.pop(field)
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error
        # Only the missing field should be in error if all others are valid
        assert len(errors) == 1

    @pytest.mark.parametrize("field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib deine E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
    ])
    @pytest.mark.parametrize("blank_value", ["", "   ", "\n", "\t"])
    def test_blank_fields_return_error(self, valid_form_data, field, expected_error, blank_value):
        # Arrange
        data = valid_form_data.copy()
        data[field] = blank_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error
        assert len(errors) == 1

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "foo@bar",
        "foo@bar.",
        "foo@.com",
        "foo@bar,com",
        "foo bar@baz.com",
        "foo@baz@bar.com",
        "foo@baz .com",
        "foo@baz.com ",
        " foo@baz.com",
        "foo@baz"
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
        assert len(errors) == 1

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "   "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert len(errors) == 1

    @pytest.mark.parametrize("privacy_value", [
        "", "false", "False", "TRUE", "True", "1", "yes", "on", "0", "tru", " true", "true ", "  true  "
    ])
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        data = valid_form_data.copy()
        data["privacy"] = privacy_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 1

    def test_missing_and_invalid_fields_report_all_errors(self):
        # Arrange
        data = {
            "first_name": "",
            "last_name": " ",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Email is not blank, so should show invalid format error
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(errors) == 6

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["foo"] = "bar"
        data["another"] = "value"
        # Act
        status, result = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert result == data

    def test_returns_input_data_unmodified_on_success(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        # Act
        status, result = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert result is data  # Should be the exact same object

    def test_returns_error_map_with_correct_keys_and_messages(self):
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
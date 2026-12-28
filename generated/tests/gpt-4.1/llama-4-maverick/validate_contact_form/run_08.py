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

    @pytest.mark.parametrize("missing_field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib deine E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
        ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
    ])
    def test_missing_fields_return_error(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert missing_field in errors
        assert errors[missing_field] == expected_error

    @pytest.mark.parametrize("field,blank_value,expected_error", [
        ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
        ("last_name", "\t", "Bitte gib deinen Nachnamen ein"),
        ("email", " ", "Bitte gib deine E-Mail-Adresse ein"),
        ("subject", "\n", "Bitte gib einen Betreff ein"),
        ("message", "", "Bitte gib eine Nachricht ein"),
    ])
    def test_blank_fields_return_error(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = blank_value
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert field in errors
        assert errors[field] == expected_error

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "foo@bar",
        "foo@bar.",
        "foo@.com",
        "foo@bar,com",
        "foo bar@baz.com",
        "foo@baz..com",
        "@baz.com",
        "foo@bazcom",
        "foo@baz.c",
        "foo@baz.123",
        "foo@baz.abc def",
    ])
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = invalid_email
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    @pytest.mark.parametrize("privacy_value", [
        "True", "TRUE", "false", "False", "1", "yes", "on", "", None, " true", "true ", "tru", "ture"
    ])
    def test_privacy_must_be_exactly_true(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value if privacy_value is not None else ""
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert "privacy" in errors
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
        assert len(errors) == 3

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["unexpected"] = "should be ignored"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_returns_all_errors_for_all_blank_fields(self):
        # Arrange
        input_data = {
            "first_name": " ",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": ""
        }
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

    def test_input_dict_is_not_modified(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        original = input_data.copy()
        # Act
        validate_contact_form(input_data)
        # Assert
        assert input_data == original
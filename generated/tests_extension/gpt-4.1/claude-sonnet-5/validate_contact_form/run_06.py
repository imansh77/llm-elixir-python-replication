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
        # Act
        result = validate_contact_form(valid_form_data)
        # Assert
        assert result == ("ok", valid_form_data)

    @pytest.mark.parametrize(
        "field, value, expected_error",
        [
            ("first_name", "", "Bitte gib deinen Vornamen ein"),
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "", "Bitte gib deinen Nachnamen ein"),
            ("last_name", "   ", "Bitte gib deinen Nachnamen ein"),
            ("email", "", "Bitte gib deine E-Mail-Adresse ein"),
            ("email", "   ", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "", "Bitte gib einen Betreff ein"),
            ("subject", "   ", "Bitte gib einen Betreff ein"),
            ("message", "", "Bitte gib eine Nachricht ein"),
            ("message", "   ", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_fields_return_correct_error(self, valid_form_data, field, value, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data[field] = value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error
        assert len(errors) == 1

    @pytest.mark.parametrize(
        "field, expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_missing_fields_return_blank_error(self, valid_form_data, field, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data.pop(field)
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error
        assert len(errors) == 1

    @pytest.mark.parametrize(
        "email",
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
            "foo@bar. com",
            "foo@ bar.com",
            "foo@bar .com",
        ]
    )
    def test_invalid_email_format(self, valid_form_data, email):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = email
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(errors) == 1

    def test_email_blank_does_not_trigger_invalid_email_message(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = ""
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert "Bitte gib eine gültige E-Mail-Adresse ein" not in errors.values()

    @pytest.mark.parametrize(
        "privacy_value",
        ["", "false", "False", "TRUE", "True", "yes", "1", "0", None, "tru", " true", "true "]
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
        assert len(errors) == 1

    def test_missing_privacy_field(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data.pop("privacy")
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 1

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
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Email is not blank, so should get invalid email message
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(errors) == 3

    def test_all_fields_blank(self):
        # Arrange
        data = {
            "first_name": " ",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": ""
        }
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 6

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["foo"] = "bar"
        data["another"] = "field"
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
        assert len(errors) == 5

    def test_email_with_leading_and_trailing_spaces_is_valid(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "  anna@example.com  "
        # Act
        result = validate_contact_form(data)
        # Assert
        assert result == ("ok", data)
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

    @pytest.mark.parametrize("field, value, expected_error", [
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
    ])
    def test_blank_fields_return_error(self, valid_form_data, field, value, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data[field] = value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error
        assert len(errors) == 1

    @pytest.mark.parametrize("missing_field, expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib deine E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
    ])
    def test_missing_fields_return_error(self, valid_form_data, missing_field, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data.pop(missing_field)
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[missing_field] == expected_error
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
        "foo@baz..com",
        "@baz.com",
        "foo@.com",
        "foo@baz.c",
        "foo@bazcom",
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

    def test_email_blank_prioritizes_blank_error(self, valid_form_data):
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
        "", "false", "False", "TRUE", "True", "1", "yes", "on", None, "   ", "tru", "TRUE ", " true"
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
        # Email is not blank, so should get invalid email error
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(errors) == 3

    def test_all_fields_blank(self, valid_form_data):
        # Arrange
        data = {k: "   " for k in valid_form_data}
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
        data["another"] = "value"
        # Act
        status, result = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert result == data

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

    def test_returns_input_dict_unmodified_on_success(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        # Act
        status, returned_data = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert returned_data is data or returned_data == data
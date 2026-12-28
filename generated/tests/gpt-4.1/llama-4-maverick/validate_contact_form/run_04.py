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
        input_data = valid_form_data.copy()
        input_data.pop(field)
        # Act
        status, errors = validate_contact_form(input_data)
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
    def test_blank_fields_return_error(self, valid_form_data, field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error
        assert len(errors) == 1

    def test_blank_privacy_returns_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 1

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
        "foo@bar.123",
        "foo@bar. com",
        "foo@ bar.com",
        "foo@bar .com",
        "foo@bar.com ",
        " foo@bar.com",
    ])
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = invalid_email
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert len(errors) == 1

    @pytest.mark.parametrize("privacy_value", [
        "True", "TRUE", "false", "False", "1", "yes", "on", "checked", "", "   ", "tru", "TRUE ", " true"
    ])
    def test_privacy_must_be_exactly_true(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value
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
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Email is blank, so only blank error, not format error
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert len(errors) == 3

    def test_multiple_invalid_fields_all_errors_returned(self, valid_form_data):
        # Arrange
        input_data = {
            "first_name": " ",
            "last_name": "",
            "email": "invalidemail",
            "subject": "",
            "message": " ",
            "privacy": "no"
        }
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 6

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["unexpected"] = "foobar"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_returns_input_dict_unmodified_on_success(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        status, returned_data = validate_contact_form(input_data)
        # Assert
        assert status == "ok"
        assert returned_data is input_data

    def test_returns_error_map_with_only_expected_fields(self, valid_form_data):
        # Arrange
        input_data = {}
        # Add an unknown field, but leave all expected fields missing
        input_data["foo"] = "bar"
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        # Only expected fields should be in error map
        assert set(errors.keys()) == {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }
        assert "foo" not in errors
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

    @pytest.mark.parametrize("field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib deine E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
        ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
    ])
    def test_blank_fields_return_error(self, valid_form_data, field, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data[field] = "   "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error

    def test_invalid_email_format(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "notanemail"
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("email", [
        "foo@bar",           # missing TLD
        "foo@bar.",          # trailing dot
        "foo@.com",          # missing domain
        "foo@@bar.com",      # double @
        "foo bar@baz.com",   # space in local part
        "foo@baz .com",      # space in domain
        "foo@baz,com",       # comma instead of dot
        "@baz.com",          # missing local part
        "foo@bazcom",        # missing dot
        "foo@baz.c",         # single char TLD (allowed by regex, but let's check)
    ])
    def test_various_invalid_emails(self, valid_form_data, email):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = email
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("privacy_value", [
        "True", "TRUE", "false", "False", "1", "yes", "", "   ", "tru", "True ", " true"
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

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "   "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        # Should not show the regex error

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["foo"] = "bar"
        data["another"] = "value"
        # Act
        result = validate_contact_form(data)
        # Assert
        assert result == ("ok", data)

    def test_returns_input_data_unmodified_on_success(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        # Act
        status, returned_data = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert returned_data is data  # Should be the exact same object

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

    def test_whitespace_trimmed_for_validation(self, valid_form_data):
        # Arrange
        data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster ",
            "email": "  anna@example.com ",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true"
        }
        # Act
        status, returned_data = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert returned_data == data

    def test_email_with_leading_trailing_spaces_is_valid(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "  anna@example.com  "
        # Act
        status, returned_data = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert returned_data == data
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

    @pytest.mark.parametrize("missing_field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
        ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
    ])
    def test_missing_required_fields(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert missing_field in error_map
        assert error_map[missing_field] == expected_error

    @pytest.mark.parametrize("field", [
        "first_name", "last_name", "email", "subject", "message"
    ])
    def test_blank_fields_are_invalid(self, valid_form_data, field):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = "   "
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert field in error_map
        # Check correct error message for each field
        expected_messages = {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }
        assert error_map[field] == expected_messages[field]

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "foo@bar",           # missing TLD
        "foo@.com",          # missing domain
        "foo@bar.",          # missing TLD
        "foo@bar,com",       # invalid char
        "foo bar@baz.com",   # space in local part
        "foo@baz .com",      # space in domain
        "@baz.com",          # missing local part
        "foo@baz@com",       # multiple @
        "foo@baz..com",      # double dot
        "foo@baz.c",         # single char TLD (should be valid by regex, but let's check)
        "foo@baz",           # missing dot
    ])
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = invalid_email
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert "email" in error_map
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert "email" in error_map
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not trigger regex error, only blank error

    @pytest.mark.parametrize("privacy_value", [
        "", "false", "False", "TRUE", "True", "1", "yes", "on", "0", "tru", " true", "true ", "True ", None
    ])
    def test_privacy_must_be_exactly_true(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        if privacy_value is None:
            input_data.pop("privacy")
        else:
            input_data["privacy"] = privacy_value
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert "privacy" in error_map
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert "first_name" in error_map
        assert "email" in error_map
        assert "privacy" in error_map
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["another"] = "field"
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data

    def test_returns_original_dict_unmodified_on_success(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert data is input_data or data == input_data

    def test_returns_error_map_with_all_errors(self):
        # Arrange
        input_data = {}
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert set(error_map.keys()) == {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["subject"] == "Bitte gib einen Betreff ein"
        assert error_map["message"] == "Bitte gib eine Nachricht ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_whitespace_trimmed_for_required_fields(self, valid_form_data):
        # Arrange
        input_data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster ",
            "email": " anna@example.com ",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true"
        }
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data

    def test_email_with_leading_trailing_spaces_is_valid(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "  anna@example.com  "
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data
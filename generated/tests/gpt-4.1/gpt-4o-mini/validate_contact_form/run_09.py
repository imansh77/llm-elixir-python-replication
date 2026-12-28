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
        "first_name", "last_name", "subject", "message"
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
        # Check correct error message
        expected_messages = {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }
        assert error_map[field] == expected_messages[field]

    @pytest.mark.parametrize("email", [
        "", "   ", "notanemail", "foo@", "@bar.com", "foo@bar", "foo@bar.", "foo@.com", "foo bar@baz.com", "foo@bar@baz.com"
    ])
    def test_invalid_email_formats(self, valid_form_data, email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert "email" in error_map
        # If email is blank, only blank error is shown
        if not email.strip():
            assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        else:
            assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("privacy_value", [
        "", "   ", "True", "TRUE", "false", "False", "1", "yes", "on", "tru", "TRUE ", " true"
    ])
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert "privacy" in error_map
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_must_be_exactly_true(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = "true"
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = " "
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # No error for other fields
        assert "last_name" not in error_map
        assert "subject" not in error_map
        assert "message" not in error_map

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

    def test_fields_with_leading_and_trailing_whitespace(self, valid_form_data):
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

    def test_missing_all_fields(self):
        # Arrange
        input_data = {}
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        expected_fields = [
            "first_name", "last_name", "email", "subject", "message", "privacy"
        ]
        for field in expected_fields:
            assert field in error_map

    def test_email_blank_no_regex_validation(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not raise regex error, only blank error

    def test_error_map_contains_only_invalid_fields(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["email"] = "notanemail"
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert set(error_map.keys()) == {"first_name", "email"}
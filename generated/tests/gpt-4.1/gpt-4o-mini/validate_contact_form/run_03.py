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
        result, data = validate_contact_form(valid_form_data)
        # Assert
        assert result == "ok"
        assert data == valid_form_data

    @pytest.mark.parametrize(
        "missing_field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
            ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
        ]
    )
    def test_missing_required_fields(self, valid_form_data, missing_field, expected_error):
        # Arrange
        form_data = valid_form_data.copy()
        form_data.pop(missing_field)
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert missing_field in errors
        assert errors[missing_field] == expected_error

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "\t", "Bitte gib deinen Nachnamen ein"),
            ("email", " ", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "\n", "Bitte gib einen Betreff ein"),
            ("message", "   ", "Bitte gib eine Nachricht ein"),
            ("privacy", " ", "Bitte bestätige die Datenschutzrichtlinie"),
        ]
    )
    def test_blank_fields_are_invalid(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        form_data = valid_form_data.copy()
        form_data[field] = blank_value
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert field in errors
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "invalid_email",
        [
            "notanemail",
            "foo@bar",
            "foo@bar.",
            "foo@.com",
            "foo@bar,com",
            "foo bar@baz.com",
            "foo@baz@com",
            "foo@baz .com",
            "foo@baz.c",
            "@baz.com",
            "foo@bazcom",
            "foo@baz..com",
        ]
    )
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["email"] = invalid_email
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["email"] = "   "
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not trigger regex error

    @pytest.mark.parametrize(
        "privacy_value",
        ["True", "TRUE", "false", "False", "1", "yes", "on", "tru", "", "   ", None]
    )
    def test_privacy_must_be_exactly_true(self, valid_form_data, privacy_value):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["privacy"] = "" if privacy_value is None else str(privacy_value)
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert "privacy" in errors
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["first_name"] = " "
        form_data["email"] = "notanemail"
        form_data["privacy"] = "false"
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 3

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        form_data = valid_form_data.copy()
        form_data["unexpected"] = "should be ignored"
        # Act
        result, data = validate_contact_form(form_data)
        # Assert
        assert result == "ok"
        assert data == form_data

    def test_returns_original_input_on_success(self, valid_form_data):
        # Act
        result, data = validate_contact_form(valid_form_data)
        # Assert
        assert data is valid_form_data or data == valid_form_data

    def test_returns_error_map_with_all_missing_fields(self):
        # Arrange
        form_data = {}
        # Act
        result, errors = validate_contact_form(form_data)
        # Assert
        assert result == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
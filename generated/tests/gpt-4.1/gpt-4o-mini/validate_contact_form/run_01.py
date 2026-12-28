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

class TestValidateContactFormSuccess:
    def test_valid_data_returns_ok_and_input(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data

    def test_valid_data_with_extra_fields_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["unexpected"] = "ignored"
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data

    def test_valid_data_with_whitespace_trimmed(self, valid_form_data):
        # Arrange
        input_data = {k: f"  {v}  " for k, v in valid_form_data.items()}
        # Act
        result, data = validate_contact_form(input_data)
        # Assert
        assert result == "ok"
        assert data == input_data

class TestValidateContactFormMissingOrBlankFields:
    @pytest.mark.parametrize("missing_field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
        ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
    ])
    def test_missing_field_returns_error(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map[missing_field] == expected_error
        assert len(error_map) == 1

    @pytest.mark.parametrize("blank_field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
        ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
    ])
    def test_blank_field_returns_error(self, valid_form_data, blank_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[blank_field] = "   "
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map[blank_field] == expected_error
        assert len(error_map) == 1

    def test_multiple_missing_fields_returns_all_errors(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        del input_data["first_name"]
        del input_data["email"]
        del input_data["privacy"]
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_all_fields_blank_returns_all_errors(self, valid_form_data):
        # Arrange
        input_data = {k: "   " for k in valid_form_data}
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

class TestValidateContactFormEmailValidation:
    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "foo@bar",
        "foo@bar.",
        "@bar.com",
        "foo@.com",
        "foo@bar,com",
        "foo bar@baz.com",
        "foo@bar@baz.com",
        "foo@bar..com",
        "foo@bar .com",
        "foo@bar.com ",
        " foo@bar.com",
        "foo@bar .com",
        "foo@bar.c",
        "foo@bar"
    ])
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = invalid_email
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(error_map) == 1

    def test_email_missing_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        del input_data["email"]
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(error_map) == 1

class TestValidateContactFormPrivacyValidation:
    @pytest.mark.parametrize("privacy_value", [
        "True", "TRUE", "false", "False", "1", "yes", "on", "", "   ", None
    ])
    def test_privacy_invalid_values(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        if privacy_value is None:
            del input_data["privacy"]
        else:
            input_data["privacy"] = privacy_value
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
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

class TestValidateContactFormCombinedErrors:
    def test_multiple_invalid_fields(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = "   "
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_blank_email_and_invalid_privacy(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        input_data["privacy"] = "no"
        # Act
        result, error_map = validate_contact_form(input_data)
        # Assert
        assert result == "error"
        assert error_map == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
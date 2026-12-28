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
    def test_missing_fields_return_error(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert missing_field in result[1]
        assert result[1][missing_field] == expected_error

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "\t", "Bitte gib deinen Nachnamen ein"),
            ("email", " ", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "\n", "Bitte gib einen Betreff ein"),
            ("message", "", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_fields_return_error(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = blank_value
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert field in result[1]
        assert result[1][field] == expected_error

    @pytest.mark.parametrize(
        "email_value",
        [
            "notanemail",
            "foo@bar",
            "foo@bar.",
            "foo@.com",
            "foo@@bar.com",
            "foo bar@baz.com",
            "foo@bar@baz.com",
            "foo@bar,com",
            "foo@bar..com",
            "foo@bar .com",
            "foo@bar.com ",
            " foo@bar.com",
        ]
    )
    def test_invalid_email_format(self, valid_form_data, email_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email_value
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "email" in result[1]
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_triggers_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not trigger regex error, only blank error

    @pytest.mark.parametrize(
        "privacy_value",
        ["", "false", "False", "TRUE", "True", "1", "yes", "on", "0", "tru", " true", "true "]
    )
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "privacy" in result[1]
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Should not include errors for fields that are valid

    def test_all_fields_missing_returns_all_errors(self):
        # Arrange
        input_data = {}
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["another"] = "field"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_input_dict_is_not_modified(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        original = input_data.copy()
        # Act
        validate_contact_form(input_data)
        # Assert
        assert input_data == original

    def test_whitespace_trimmed_for_validation(self, valid_form_data):
        # Arrange
        input_data = {
            "first_name": "  Anna  ",
            "last_name": "\tMuster\n",
            "email": " anna@example.com ",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true"
        }
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)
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
            ("first_name", "", "Bitte gib deinen Vornamen ein"),
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "", "Bitte gib deinen Nachnamen ein"),
            ("last_name", "   ", "Bitte gib deinen Nachnamen ein"),
            ("email", "", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("email", "   ", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "", "Bitte gib einen Betreff ein"),
            ("subject", "   ", "Bitte gib einen Betreff ein"),
            ("message", "", "Bitte gib eine Nachricht ein"),
            ("message", "   ", "Bitte gib eine Nachricht ein"),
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
            "foo@bar,com",
            "foo bar@baz.com",
            "foo@baz@bar.com",
            "foo@baz .com",
            "foo@baz.c",
            "foo@baz..com",
            "foo@baz.com ",
            " foo@baz.com",
        ]
    )
    def test_invalid_email_format_returns_error(self, valid_form_data, email_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email_value
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "email" in result[1]
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_with_leading_and_trailing_spaces_is_trimmed(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "  anna@example.com  "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "",
            "false",
            "False",
            "TRUE",
            "True",
            "1",
            "yes",
            "on",
            "0",
            "tru",
            " true ",
        ]
    )
    def test_invalid_privacy_values_return_error(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "privacy" in result[1]
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned_together(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "first_name" in result[1]
        assert "email" in result[1]
        assert "privacy" in result[1]
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not show format error

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["another"] = "value"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_returns_original_input_dict_on_success(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[1] is input_data

    def test_returns_new_error_map_dict_on_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert isinstance(result[1], dict)
        assert result[1] is not input_data
        assert "first_name" in result[1]
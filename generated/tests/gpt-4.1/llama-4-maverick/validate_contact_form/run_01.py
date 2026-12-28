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
        ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
        ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
    ])
    def test_missing_fields_return_error(self, valid_form_data, field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(field)
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert field in result[1]
        assert result[1][field] == expected_error

    @pytest.mark.parametrize("field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
    ])
    def test_blank_fields_return_error(self, valid_form_data, field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert field in result[1]
        assert result[1][field] == expected_error

    def test_blank_privacy_returns_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "privacy" in result[1]
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "foo@bar",
        "foo@bar.",
        "foo@.com",
        "foo@bar,com",
        "foo bar@baz.com",
        "foo@baz@baz.com",
        "foo@baz .com",
        "foo@baz.com ",
        " foo@baz.com",
        "foo@baz",
        "@baz.com",
        "foo@.com",
        "foo@baz.c",
        "foo@baz..com",
    ])
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = invalid_email
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "email" in result[1]
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_with_leading_trailing_spaces_is_trimmed(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "  anna@example.com  "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "ok"

    def test_email_blank_only_triggers_blank_error_not_format(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not include a regex error, just the blank error

    @pytest.mark.parametrize("privacy_value", [
        "True", "TRUE", "false", "False", "1", "yes", "on", "", "   ", "tru", "TRUE ", " true"
    ])
    def test_privacy_must_be_exactly_true(self, valid_form_data, privacy_value):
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
        assert "first_name" in result[1]
        assert "email" in result[1]
        assert "privacy" in result[1]
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["another"] = "field"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "ok"
        assert result[1] == input_data

    def test_returns_unmodified_input_on_success(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[1] is input_data

    def test_returns_error_map_with_only_failed_fields(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["subject"] = ""
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert set(result[1].keys()) == {"first_name", "subject"}
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["subject"] == "Bitte gib einen Betreff ein"

    def test_all_fields_missing(self):
        # Arrange
        input_data = {}
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert set(result[1].keys()) == {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
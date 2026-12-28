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

    @pytest.mark.parametrize("field,expected_error", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
    ])
    def test_missing_required_fields(self, valid_form_data, field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = ""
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
    def test_blank_fields_with_whitespace(self, valid_form_data, field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert field in result[1]
        assert result[1][field] == expected_error

    def test_missing_privacy_field(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop("privacy")
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "privacy" in result[1]
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    @pytest.mark.parametrize("privacy_value", [
        "", "false", "False", "TRUE", "True", "1", "yes", "on", "0", "tru", "truE", "tRue", "TruE"
    ])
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

    @pytest.mark.parametrize("email", [
        "notanemail",
        "foo@bar",
        "foo@bar.",
        "foo@.com",
        "foo@bar,com",
        "foo@bar@baz.com",
        "foo bar@baz.com",
        "foo@baz .com",
        "foo@baz. com",
        "@baz.com",
        "foo@bazcom",
        "foo@baz.c",
        "foo@baz..com",
        "foo@baz.com ",
        " foo@baz.com",
        "foo@baz .com",
        "foo@baz.com.",
        "foo@baz.com..",
        "foo@baz,com",
        "foo@baz"
    ])
    def test_invalid_email_formats(self, valid_form_data, email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "email" in result[1]
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_with_leading_and_trailing_whitespace(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "  anna@example.com  "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_email_empty_string_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = ""
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not show regex error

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

    def test_missing_multiple_fields(self):
        # Arrange
        input_data = {
            "first_name": "",
            "privacy": "true"
        }
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert result[1]["subject"] == "Bitte gib einen Betreff ein"
        assert result[1]["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in result[1]

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["baz"] = "qux"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_privacy_must_be_exactly_true(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = "True"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_all_fields_blank(self):
        # Arrange
        input_data = {
            "first_name": " ",
            "last_name": " ",
            "email": " ",
            "subject": " ",
            "message": " ",
            "privacy": " "
        }
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert result[1]["subject"] == "Bitte gib einen Betreff ein"
        assert result[1]["message"] == "Bitte gib eine Nachricht ein"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_input_dict_is_not_modified(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        original = input_data.copy()
        # Act
        validate_contact_form(input_data)
        # Assert
        assert input_data == original
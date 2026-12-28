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
    def test_valid_input_returns_ok_and_input_data(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_valid_input_with_extra_fields_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["unexpected"] = "ignored"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_valid_input_with_whitespace_in_fields(self, valid_form_data):
        # Arrange
        input_data = {
            k: f"  {v}  " if k != "privacy" else v
            for k, v in valid_form_data.items()
        }
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

class TestValidateContactFormMissingOrBlankFields:
    @pytest.mark.parametrize("missing_field,expected_error", [
        ("first_name", "Bitte gib deinen first name ein"),
        ("last_name", "Bitte gib deinen last name ein"),
        ("email", "Bitte gib deinen email ein"),
        ("subject", "Bitte gib deinen subject ein"),
        ("message", "Bitte gib deinen message ein"),
        ("privacy", "Bitte gib deinen privacy ein"),
    ])
    def test_missing_required_field(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert missing_field in result[1]
        assert result[1][missing_field] == expected_error

    @pytest.mark.parametrize("blank_field,expected_error", [
        ("first_name", "Bitte gib deinen first name ein"),
        ("last_name", "Bitte gib deinen last name ein"),
        ("email", "Bitte gib deinen email ein"),
        ("subject", "Bitte gib deinen subject ein"),
        ("message", "Bitte gib deinen message ein"),
        ("privacy", "Bitte gib deinen privacy ein"),
    ])
    def test_blank_required_field(self, valid_form_data, blank_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[blank_field] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert blank_field in result[1]
        assert result[1][blank_field] == expected_error

    def test_multiple_missing_fields_returns_all_errors(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        del input_data["first_name"]
        del input_data["email"]
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "first_name" in result[1]
        assert "email" in result[1]
        assert result[1]["first_name"] == "Bitte gib deinen first name ein"
        assert result[1]["email"] == "Bitte gib deinen email ein"

    def test_multiple_blank_fields_returns_all_errors(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["last_name"] = " "
        input_data["subject"] = ""
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "last_name" in result[1]
        assert "subject" in result[1]
        assert result[1]["last_name"] == "Bitte gib deinen last name ein"
        assert result[1]["subject"] == "Bitte gib deinen subject ein"

class TestValidateContactFormEmailValidation:
    def test_invalid_email_format(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "notanemail"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("email", [
        "foo@bar",           # missing TLD
        "foo@",              # missing domain
        "@bar.com",          # missing local part
        "foo bar@baz.com",   # space in local part
        "foo@baz .com",      # space in domain
        "foo@baz",           # missing dot
        "foo@.com",          # domain starts with dot
        "foo@baz.c",         # single char TLD (should still pass, but let's check)
        "foo@@baz.com",      # double @
        "foo@baz@com",       # double @
        "foo@baz,com",       # comma instead of dot
        "foo@baz..com",      # double dot
    ])
    def test_various_invalid_email_formats(self, valid_form_data, email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_blank_email_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        # Should only show the blank error, not the format error
        assert result[1]["email"] == "Bitte gib deinen email ein"

    def test_missing_email_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        del input_data["email"]
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib deinen email ein"

class TestValidateContactFormPrivacyValidation:
    @pytest.mark.parametrize("privacy_value", [
        "True", "TRUE", "false", "False", "1", "yes", "on", "", "   ", None
    ])
    def test_privacy_not_exact_true(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = privacy_value if privacy_value is not None else ""
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        # If privacy is blank, error message is for blank, else for invalid
        if not input_data["privacy"].strip():
            assert result[1]["privacy"] == "Bitte gib deinen privacy ein"
        else:
            assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_missing(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        del input_data["privacy"]
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["privacy"] == "Bitte gib deinen privacy ein"

    def test_privacy_true_is_accepted(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = "true"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "ok"

class TestValidateContactFormMultipleErrors:
    def test_multiple_invalid_fields(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["email"] = "notanemail"
        input_data["privacy"] = "no"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "first_name" in result[1]
        assert "email" in result[1]
        assert "privacy" in result[1]
        assert result[1]["first_name"] == "Bitte gib deinen first name ein"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_all_fields_missing(self):
        # Arrange
        input_data = {}
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        for field in ["first_name", "last_name", "email", "subject", "message", "privacy"]:
            assert field in result[1]
            assert result[1][field] == f"Bitte gib deinen {field.replace('_', ' ')} ein"

class TestValidateContactFormInputIntegrity:
    def test_returns_exact_input_dict_on_success(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "ok"
        assert result[1] is input_data  # Should be the exact same object

    def test_does_not_modify_input_dict_on_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "invalid"
        original = input_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        # Input dict should not be modified
        assert input_data == original
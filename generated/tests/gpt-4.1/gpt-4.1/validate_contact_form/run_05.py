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

    def test_valid_input_with_whitespace_trimmed_fields(self, valid_form_data):
        # Arrange
        input_data = {
            k: f"  {v}  " if k != "privacy" else v
            for k, v in valid_form_data.items()
        }
        # Act
        result = validate_contact_form(input_data)
        # Assert
        # The function does not trim, but only checks for non-empty after strip
        assert result == ("ok", input_data)

class TestValidateContactFormMissingOrBlankFields:
    @pytest.mark.parametrize(
        "field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_missing_field(self, valid_form_data, field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(field)
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert field in result[1]
        assert result[1][field] == expected_error

    @pytest.mark.parametrize(
        "field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_field(self, valid_form_data, field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = ""
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert field in result[1]
        assert result[1][field] == expected_error

    @pytest.mark.parametrize(
        "field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_whitespace_only_field(self, valid_form_data, field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert field in result[1]
        assert result[1][field] == expected_error

    def test_multiple_missing_fields(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        del input_data["first_name"]
        del input_data["email"]
        input_data["message"] = ""
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert result[1]["message"] == "Bitte gib eine Nachricht ein"
        assert "last_name" not in result[1]
        assert "subject" not in result[1]

class TestValidateContactFormEmailValidation:
    def test_invalid_email_format(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "notanemail"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1] == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    @pytest.mark.parametrize("email", [
        "foo@bar",           # missing TLD
        "foo@.com",          # missing domain
        "foo@bar.",          # missing TLD
        "foo@@bar.com",      # double @
        "foo bar@baz.com",   # space in local part
        "foo@baz .com",      # space in domain
        "foo@baz,com",       # comma instead of dot
        "@baz.com",          # missing local part
        "foo@bazcom",        # missing dot
        "foo@baz.c",         # single char TLD (allowed by regex, but let's check)
        "foo@baz..com",      # double dot
        "foo@baz.com ",      # trailing space
        " foo@baz.com",      # leading space
    ])
    def test_various_invalid_emails(self, valid_form_data, email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = email
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert "email" in result[1]
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_blank_email_only_shows_blank_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not show format error

    def test_valid_email_with_plus_and_subdomain(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "foo.bar+baz@sub.example.co.uk"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "ok"

class TestValidateContactFormPrivacyValidation:
    @pytest.mark.parametrize("privacy_value", [
        "", "false", "False", "TRUE", "True", "1", "yes", "on", "0", "tru", "truE", None
    ])
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        if privacy_value is None:
            input_data.pop("privacy")
        else:
            input_data["privacy"] = privacy_value
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_field_missing(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        del input_data["privacy"]
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_field_blank(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["privacy"] = ""
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_field_true_string_is_valid(self, valid_form_data):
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
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Email should only show format error if not blank
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_all_fields_missing(self):
        # Arrange
        input_data = {}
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

class TestValidateContactFormUnknownFields:
    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["baz"] = "qux"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "ok"
        assert "foo" in input_data
        assert "baz" in input_data

    def test_only_unknown_fields(self):
        # Arrange
        input_data = {"foo": "bar", "baz": "qux"}
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result[0] == "error"
        # All required fields missing
        assert "first_name" in result[1]
        assert "last_name" in result[1]
        assert "email" in result[1]
        assert "subject" in result[1]
        assert "message" in result[1]
        assert "privacy" in result[1]
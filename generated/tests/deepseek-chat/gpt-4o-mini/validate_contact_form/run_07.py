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

class TestValidateContactFormHappyPath:
    def test_valid_form_returns_ok_and_data(self, valid_form_data):
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

class TestValidateContactFormRequiredFields:
    @pytest.mark.parametrize("field", [
        "first_name",
        "last_name",
        "email",
        "subject",
        "message",
        "privacy"
    ])
    def test_missing_field_returns_error(self, valid_form_data, field):
        invalid_data = valid_form_data.copy()
        del invalid_data[field]
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert field in errors

    @pytest.mark.parametrize("field,error_msg", [
        ("first_name", "Bitte gib deinen Vornamen ein"),
        ("last_name", "Bitte gib deinen Nachnamen ein"),
        ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
        ("subject", "Bitte gib einen Betreff ein"),
        ("message", "Bitte gib eine Nachricht ein"),
        ("privacy", "Bitte bestätige die Datenschutzrichtlinie")
    ])
    def test_blank_field_returns_error(self, valid_form_data, field, error_msg):
        invalid_data = valid_form_data.copy()
        invalid_data[field] = "   "
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert errors[field] == error_msg

class TestValidateContactFormEmail:
    @pytest.mark.parametrize("email", [
        "invalid",
        "missing@dot",
        "spaces in@email.com",
        "@missingusername.com",
        "missingdomain@.com",
        "double..dots@example.com",
        "invalid@missingtld."
    ])
    def test_invalid_email_returns_error(self, valid_form_data, email):
        invalid_data = valid_form_data.copy()
        invalid_data["email"] = email
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("email", [
        "valid@example.com",
        "valid.name@example.com",
        "valid+tag@example.com",
        "valid@sub.domain.com"
    ])
    def test_valid_email_passes_validation(self, valid_form_data, email):
        valid_data = valid_form_data.copy()
        valid_data["email"] = email
        status, _ = validate_contact_form(valid_data)
        assert status == "ok"

class TestValidateContactFormPrivacy:
    def test_invalid_privacy_value_returns_error(self, valid_form_data):
        invalid_values = ["False", "TRUE", "false", "1", "0", "yes", "no", ""]
        for value in invalid_values:
            invalid_data = valid_form_data.copy()
            invalid_data["privacy"] = value
            status, errors = validate_contact_form(invalid_data)
            assert status == "error"
            assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

class TestValidateContactFormMultipleErrors:
    def test_multiple_errors_returned(self, valid_form_data):
        invalid_data = {
            "first_name": "  ",
            "last_name": "",
            "email": "notanemail",
            "privacy": "false"
        }
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert len(errors) == 5  # All missing fields + invalid email format
        assert "first_name" in errors
        assert "last_name" in errors
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "privacy" in errors

class TestValidateContactFormUnknownFields:
    def test_unknown_fields_are_ignored(self, valid_form_data):
        extended_data = valid_form_data.copy()
        extended_data["unknown_field"] = "some value"
        extended_data["another_field"] = ""
        status, data = validate_contact_form(extended_data)
        assert status == "ok"
        assert "unknown_field" not in data  # Original function doesn't include unknown fields
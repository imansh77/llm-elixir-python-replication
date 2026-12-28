import pytest
from implementation import validate_contact_form

# Fixture for valid form data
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
    def test_valid_form(self, valid_form_data):
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

    @pytest.mark.parametrize("field_to_remove", [
        "first_name", "last_name", "email", "subject", "message", "privacy"
    ])
    def test_missing_fields(self, valid_form_data, field_to_remove):
        invalid_data = valid_form_data.copy()
        del invalid_data[field_to_remove]
        status, error_map = validate_contact_form(invalid_data)
        assert status == "error"
        assert field_to_remove in error_map

    @pytest.mark.parametrize("field_to_empty", [
        "first_name", "last_name", "email", "subject", "message"
    ])
    def test_empty_fields(self, valid_form_data, field_to_empty):
        invalid_data = valid_form_data.copy()
        invalid_data[field_to_empty] = ""
        status, error_map = validate_contact_form(invalid_data)
        assert status == "error"
        assert field_to_empty in error_map

    @pytest.mark.parametrize("field_to_whitespace", [
        "first_name", "last_name", "email", "subject", "message"
    ])
    def test_whitespace_fields(self, valid_form_data, field_to_whitespace):
        invalid_data = valid_form_data.copy()
        invalid_data[field_to_whitespace] = "   "
        status, error_map = validate_contact_form(invalid_data)
        assert status == "error"
        assert field_to_whitespace in error_map

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing@dot",
        "spaces in@email.com",
        "@missinglocal.com",
        "missingdomain@.com",
        "invalid@com"
    ])
    def test_invalid_email_formats(self, valid_form_data, invalid_email):
        invalid_data = valid_form_data.copy()
        invalid_data["email"] = invalid_email
        status, error_map = validate_contact_form(invalid_data)
        assert status == "error"
        assert "email" in error_map
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("invalid_privacy_value", [
        "", "false", "TRUE", "1", True, "on", "yes"
    ])
    def test_invalid_privacy_values(self, valid_form_data, invalid_privacy_value):
        invalid_data = valid_form_data.copy()
        invalid_data["privacy"] = str(invalid_privacy_value)
        status, error_map = validate_contact_form(invalid_data)
        assert status == "error"
        assert "privacy" in error_map
        assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors(self):
        invalid_data = {
            "first_name": "",  # Empty
            "last_name": "",   # Empty
            "email": "invalid", # Invalid format
            "subject": "   ",  # Whitespace only
            "message": "",     # Empty
            "privacy": "false" # Invalid privacy
        }
        status, error_map = validate_contact_form(invalid_data)
        assert status == "error"
        assert len(error_map) == 6
        assert all(field in error_map for field in [
            "first_name", "last_name", "email", "subject", "message", "privacy"
        ])

    def test_unknown_fields_are_ignored(self):
        extra_data = {
            "first_name": "Test",
            "last_name": "User",
            "email": "test@example.com",
            "subject": "Test",
            "message": "Test message",
            "privacy": "true",
            "extra_field": "should_be_ignored",
            "timestamp": "123456"
        }
        status, data = validate_contact_form(extra_data)
        assert status == "ok"
        assert "extra_field" not in data
        assert "timestamp" not in data
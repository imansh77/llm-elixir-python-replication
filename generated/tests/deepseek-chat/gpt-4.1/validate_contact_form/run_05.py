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
    def test_valid_form(self, valid_form_data):
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

    def test_missing_fields(self):
        form_data = {"privacy": "true"}  # Missing all other fields
        status, error_map = validate_contact_form(form_data)
        assert status == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }

    def test_blank_fields(self):
        form_data = {
            "first_name": "",
            "last_name": " \t",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": "true"
        }
        status, error_map = validate_contact_form(form_data)
        assert status == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }

    def test_invalid_email_format(self, valid_form_data):
        invalid_emails = ["notanemail", "missing@dot", "invalid@.com"]
        for email in invalid_emails:
            form_data = valid_form_data.copy()
            form_data["email"] = email
            status, error_map = validate_contact_form(form_data)
            assert status == "error"
            assert error_map == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_privacy_values(self, valid_form_data):
        invalid_values = ["false", "True", "1", "yes", ""]
        for value in invalid_values:
            form_data = valid_form_data.copy()
            form_data["privacy"] = value
            status, error_map = validate_contact_form(form_data)
            assert status == "error"
            assert error_map == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_multiple_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        status, error_map = validate_contact_form(form_data)
        assert status == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_unknown_fields_ignored(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["unknown_field"] = "value"
        status, data = validate_contact_form(form_data)
        assert status == "ok"
        assert data == valid_form_data
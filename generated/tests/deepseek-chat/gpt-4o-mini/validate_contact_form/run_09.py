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
        form_data = {"privacy": "true"}
        status, error_map = validate_contact_form(form_data)
        assert status == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_blank_fields(self):
        form_data = {
            "first_name": "",
            "last_name": "", 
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
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_invalid_email(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Kontakt", 
            "message": "Hallo!",
            "privacy": "true"
        }
        status, error_map = validate_contact_form(form_data)
        assert status == "error"
        assert error_map == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein"
        }

    def test_invalid_privacy(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe", 
            "email": "john@example.com",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": "false"
        }
        status, error_map = validate_contact_form(form_data)
        assert status == "error"
        assert error_map == {
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_multiple_errors(self):
        form_data = {
            "first_name": "", 
            "last_name": "Doe",
            "email": "invalid",
            "subject": "Kontakt",
            "message": "",
            "privacy": "false"
        }
        status, error_map = validate_contact_form(form_data)
        assert status == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_whitespace_only_fields(self):
        form_data = {
            "first_name": "   ",
            "last_name": "   ",
            "email": "   ",
            "subject": "   ",
            "message": "   ",
            "privacy": "true"
        }
        status, error_map = validate_contact_form(form_data)
        assert status == "error"
        assert error_map == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_extra_fields_ignored(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["extra_field"] = "should be ignored"
        status, data = validate_contact_form(form_data)
        assert status == "ok"
        assert data == valid_form_data
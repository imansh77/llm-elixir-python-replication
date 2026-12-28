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
    def test_valid_input(self, valid_form_data):
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

    def test_missing_fields(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_blank_fields(self):
        status, errors = validate_contact_form({
            "first_name": "",
            "last_name": "   ",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": ""
        })
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_invalid_email_format(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["email"] = "invalid-email"
        status, errors = validate_contact_form(test_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_privacy_value(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["privacy"] = "false"
        status, errors = validate_contact_form(test_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_multiple_errors(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["first_name"] = ""
        test_data["email"] = "invalid@email"
        test_data["privacy"] = "false"
        status, errors = validate_contact_form(test_data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_extra_fields_ignored(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["extra_field"] = "some value"
        status, data = validate_contact_form(test_data)
        assert status == "ok"
        assert "extra_field" not in data
        assert data == valid_form_data

    def test_valid_with_whitespace(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["first_name"] = "  Anna  "
        test_data["last_name"] = "  Muster  "
        test_data["email"] = "  anna@example.com  "
        status, data = validate_contact_form(test_data)
        assert status == "ok"
        # Should return the original input (including whitespace)
        assert data == test_data
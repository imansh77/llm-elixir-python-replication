import pytest
from implementation import validate_contact_form

@pytest.fixture
def valid_contact_form():
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }

class TestValidateContactForm:
    def test_valid_input(self, valid_contact_form):
        status, data = validate_contact_form(valid_contact_form)
        assert status == "ok"
        assert data == valid_contact_form

    def test_missing_required_fields(self):
        status, errors = validate_contact_form({"privacy": "true"})
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_blank_required_fields(self):
        status, errors = validate_contact_form({
            "first_name": "",
            "last_name": "   ",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": "true"
        })
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_invalid_email(self, valid_contact_form):
        form_data = valid_contact_form.copy()
        form_data["email"] = "notanemail"
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein"
        }

    def test_invalid_privacy(self, valid_contact_form):
        form_data = valid_contact_form.copy()
        form_data["privacy"] = "false"
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_multiple_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "privacy": "false"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_ignores_extra_fields(self, valid_contact_form):
        form_data = valid_contact_form.copy()
        form_data["extra"] = "field"
        status, data = validate_contact_form(form_data)
        assert status == "ok"
        assert data == form_data

    def test_non_string_values(self, valid_contact_form):
        form_data = valid_contact_form.copy()
        form_data["first_name"] = 123
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein"
        }
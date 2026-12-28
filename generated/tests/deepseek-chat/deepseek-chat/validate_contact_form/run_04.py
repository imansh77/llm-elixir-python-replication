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
    def test_valid_form_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_missing_required_fields(self):
        form_data = {"privacy": "true"}
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_blank_required_fields(self):
        form_data = {
            "first_name": "  ",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_invalid_email(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        }

    def test_invalid_privacy(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "false"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_multiple_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_case_insensitive_privacy(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "TRUE"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_unknown_fields_ignored(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["unknown_field"] = "some value"
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert "unknown_field" not in result
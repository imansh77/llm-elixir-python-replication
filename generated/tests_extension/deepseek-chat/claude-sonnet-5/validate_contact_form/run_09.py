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
        result = validate_contact_form(valid_form_data)
        assert result == ("ok", valid_form_data)

    def test_missing_fields(self):
        result = validate_contact_form({"privacy": "true"})
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }

    def test_blank_fields(self):
        result = validate_contact_form({
            "first_name": "",
            "last_name": "  ",
            "email": "",
            "subject": "",
            "message": "  ",
            "privacy": "true"
        })
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }

    def test_invalid_email_format(self):
        result = validate_contact_form({
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        })
        assert result[0] == "error"
        assert result[1] == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein"
        }

    def test_invalid_privacy(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        result = validate_contact_form(valid_form_data)
        assert result[0] == "error"
        assert result[1] == {
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_missing_privacy(self, valid_form_data):
        del valid_form_data["privacy"]
        result = validate_contact_form(valid_form_data)
        assert result[0] == "error"
        assert result[1] == {
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_multiple_errors(self):
        result = validate_contact_form({
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "false"
        })
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_unknown_fields_are_ignored(self, valid_form_data):
        valid_form_data["unknown"] = "field"
        result = validate_contact_form(valid_form_data)
        assert result == ("ok", valid_form_data)
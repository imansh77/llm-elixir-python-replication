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
        form_data = {"privacy": "true"}
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert "first_name" in result[1]
        assert "last_name" in result[1]
        assert "email" in result[1]
        assert "subject" in result[1]
        assert "message" in result[1]

    def test_blank_fields(self):
        form_data = {
            "first_name": "  ",
            "last_name": "",
            "email": " ",
            "subject": "",
            "message": "  ",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert "first_name" in result[1]
        assert "last_name" in result[1]
        assert "email" in result[1]
        assert "subject" in result[1]
        assert "message" in result[1]

    def test_invalid_email(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

    def test_invalid_privacy(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "false"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_multiple_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert len(result[1]) == 6
        assert "first_name" in result[1]
        assert "last_name" in result[1]
        assert "email" in result[1]
        assert "subject" in result[1]
        assert "message" in result[1]
        assert "privacy" in result[1]

    def test_extra_fields_ignored(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["extra_field"] = "should be ignored"
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)

    def test_privacy_case_sensitive(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["privacy"] = "True"
        result = validate_contact_form(form_data)
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})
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

    def test_missing_all_fields(self):
        result = validate_contact_form({})
        assert result[0] == "error"
        assert set(result[1].keys()) == {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }

    def test_blank_fields(self):
        form_data = {
            "first_name": "  ",
            "last_name": "",
            "email": " ",
            "subject": "",
            "message": "   ",
            "privacy": "false"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert result[1]["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert result[1]["subject"] == "Bitte gib einen Betreff ein"
        assert result[1]["message"] == "Bitte gib eine Nachricht ein"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_invalid_email(self):
        form_data = {
            "first_name": "Test",
            "last_name": "User",
            "email": "invalid-email",
            "subject": "Test",
            "message": "Test",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_privacy(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["privacy"] = "false"
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_partial_invalid(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["first_name"] = ""
        form_data["email"] = "invalid"
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert "privacy" not in result[1]

    def test_extra_fields_ignored(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["extra_field"] = "should be ignored"
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)

    def test_non_string_values(self):
        form_data = {
            "first_name": 123,
            "last_name": None,
            "email": "test@example.com",
            "subject": "Test",
            "message": "Test",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1]["first_name"] == "Bitte gib deinen Vornamen ein"
        assert result[1]["last_name"] == "Bitte gib deinen Nachnamen ein"
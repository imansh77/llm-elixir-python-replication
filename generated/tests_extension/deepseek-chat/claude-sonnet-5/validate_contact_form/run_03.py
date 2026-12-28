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
        result = validate_contact_form(valid_form_data)
        assert result == ("ok", valid_form_data)

    def test_missing_fields(self):
        result = validate_contact_form({"privacy": "true"})
        assert result[0] == "error"
        errors = result[1]
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_blank_fields(self):
        form_data = {
            "first_name": "",
            "last_name": "   ",
            "email": "",
            "subject": "",
            "message": "   ",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        errors = result[1]
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Test",
            "message": "Test",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1]["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("privacy_value", ["false", "True", "1", ""])
    def test_invalid_privacy(self, valid_form_data, privacy_value):
        form_data = valid_form_data.copy()
        form_data["privacy"] = privacy_value
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1]["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        errors = result[1]
        assert len(errors) == 6
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_ignores_extra_fields(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["extra"] = "field"
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)
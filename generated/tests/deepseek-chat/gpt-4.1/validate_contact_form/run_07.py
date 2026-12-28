import pytest
from implementation import validate_contact_form

class TestValidateContactForm:
    @pytest.fixture
    def valid_data(self):
        return {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }

    def test_valid_form_returns_ok_with_input(self, valid_data):
        result, data = validate_contact_form(valid_data)
        assert result == "ok"
        assert data == valid_data

    def test_missing_all_required_fields(self):
        result, errors = validate_contact_form({})
        assert result == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_empty_values_white_space(self):
        result, errors = validate_contact_form({
            "first_name": "  ",
            "last_name": "",
            "email": "  ",
            "subject": "",
            "message": "  ",
            "privacy": ""
        })
        assert result == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_invalid_email_format(self):
        result, errors = validate_contact_form({
            "first_name": "Test",
            "last_name": "User",
            "email": "notanemail",
            "subject": "Test",
            "message": "Test",
            "privacy": "true"
        })
        assert result == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_privacy_value(self):
        result, errors = validate_contact_form({
            "first_name": "Test",
            "last_name": "User",
            "email": "test@example.com",
            "subject": "Test",
            "message": "Test",
            "privacy": "false"
        })
        assert result == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_multiple_invalid_fields(self):
        result, errors = validate_contact_form({
            "first_name": "",
            "last_name": "User",
            "email": "invalid",
            "subject": "Test",
            "message": "",
            "privacy": "false"
        })
        assert result == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_extra_fields_are_ignored(self, valid_data):
        data_with_extra = valid_data.copy()
        data_with_extra["extra_field"] = "should be ignored"
        result, data = validate_contact_form(data_with_extra)
        assert result == "ok"
        assert "extra_field" not in data

    def test_case_sensitive_privacy(self, valid_data):
        data = valid_data.copy()
        data["privacy"] = "True"
        result, errors = validate_contact_form(data)
        assert result == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}
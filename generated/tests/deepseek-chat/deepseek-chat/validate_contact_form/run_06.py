import pytest
from implementation import validate_contact_form

VALID_FORM_DATA = {
    "first_name": "Anna",
    "last_name": "Muster",
    "email": "anna@example.com",
    "subject": "Kontakt",
    "message": "Ich habe eine Frage.",
    "privacy": "true"
}

class TestValidateContactForm:
    def test_valid_form(self):
        result = validate_contact_form(VALID_FORM_DATA)
        assert result == ("ok", VALID_FORM_DATA)

    def test_missing_fields(self):
        result = validate_contact_form({})
        expected_errors = {
            "first_name": "Bitte gib deinen ersten Namen ein",
            "last_name": "Bitte gib deinen letzten Namen ein",
            "email": "Bitte gib deinen email ein",
            "subject": "Bitte gib deinen subject ein",
            "message": "Bitte gib deinen message ein",
            "privacy": "Bitte gib deinen privacy ein"
        }
        assert result == ("error", expected_errors)

    def test_blank_fields(self):
        blank_data = {
            "first_name": "  ",
            "last_name": "  ",
            "email": "  ",
            "subject": "  ",
            "message": "  ",
            "privacy": "true"
        }
        result = validate_contact_form(blank_data)
        expected_errors = {
            "first_name": "Bitte gib deinen ersten Namen ein",
            "last_name": "Bitte gib deinen letzten Namen ein",
            "email": "Bitte gib deinen email ein",
            "subject": "Bitte gib deinen subject ein",
            "message": "Bitte gib deinen message ein"
        }
        assert result == ("error", expected_errors)

    def test_invalid_email_format(self):
        data = VALID_FORM_DATA.copy()
        data["email"] = "invalid-email"
        result = validate_contact_form(data)
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

    def test_invalid_privacy_value(self):
        data = VALID_FORM_DATA.copy()
        for invalid_value in ["false", "TRUE", "1", ""]:
            data["privacy"] = invalid_value
            result = validate_contact_form(data)
            assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_multiple_errors(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        result = validate_contact_form(data)
        expected_errors = {
            "first_name": "Bitte gib deinen ersten Namen ein",
            "last_name": "Bitte gib deinen letzten Namen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib deinen subject ein",
            "message": "Bitte gib deinen message ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
        assert result == ("error", expected_errors)

    def test_unknown_fields_ignored(self):
        data = VALID_FORM_DATA.copy()
        data["unknown"] = "field"
        result = validate_contact_form(data)
        assert result == ("ok", data)
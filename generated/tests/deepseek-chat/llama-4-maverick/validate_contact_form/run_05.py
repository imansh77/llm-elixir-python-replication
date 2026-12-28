import pytest
from implementation import validate_contact_form

class TestValidateContactForm:
    @pytest.fixture
    def valid_form_data(self):
        return {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }

    def test_valid_form_returns_ok_and_original_data(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert result == ("ok", valid_form_data)

    def test_missing_fields_return_all_errors(self):
        result = validate_contact_form({"privacy": "true"})
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }

    def test_blank_fields_return_all_errors(self):
        result = validate_contact_form({
            "first_name": "",
            "last_name": "  ",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": "true"
        })
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }

    def test_invalid_email_format_returns_error(self):
        result = validate_contact_form({
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": "true"
        })
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

    def test_invalid_privacy_value_returns_error(self):
        result = validate_contact_form({
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        })
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_multiple_errors_returned_together(self):
        result = validate_contact_form({
            "first_name": "",
            "last_name": "Doe",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "maybe"
        })
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_unknown_fields_are_ignored_if_required_fields_valid(self, valid_form_data):
        extended_data = valid_form_data.copy()
        extended_data["unknown"] = "field"
        result = validate_contact_form(extended_data)
        assert result == ("ok", extended_data)

    def test_empty_form_returns_all_errors(self):
        result = validate_contact_form({})
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
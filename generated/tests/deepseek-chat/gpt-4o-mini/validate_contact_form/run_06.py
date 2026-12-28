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

class TestHappyPath:
    def test_valid_form_returns_ok_and_data(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert result == ("ok", valid_form_data)

class TestRequiredFields:
    def test_empty_first_name(self):
        form_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"first_name": "Bitte gib deinen Vornamen ein"})

    def test_whitespace_last_name(self):
        form_data = {
            "first_name": "John",
            "last_name": "   ",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"last_name": "Bitte gib deinen Nachnamen ein"})

    def test_missing_subject(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "",
            "message": "Hallo!",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"subject": "Bitte gib einen Betreff ein"})

class TestEmailValidation:
    def test_invalid_email_format(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

    def test_empty_email_shows_required_message(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

class TestPrivacyAgreement:
    def test_missing_privacy_field(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_privacy_not_true(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

class TestMultipleErrors:
    def test_multiple_invalid_fields(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        })

class TestEdgeCases:
    def test_unknown_fields_ignored(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["unknown_field"] = "should be ignored"
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)

    def test_privacy_case_sensitive(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["privacy"] = "True"
        result = validate_contact_form(form_data)
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})
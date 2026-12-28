from implementation import validate_contact_form
import pytest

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

class TestValidateContactFormHappyPath:
    def test_valid_form_returns_ok_and_input_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

class TestValidateContactFormRequiredFields:
    def test_empty_first_name(self):
        form_data = {
            "first_name": "",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_first_name(self):
        form_data = {
            "first_name": "   ",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_first_name(self):
        form_data = {
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"first_name": "Bitte gib deinen Vornamen ein"}

class TestValidateContactFormEmail:
    def test_empty_email(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_format(self):
        invalid_emails = [
            "missing@dot",
            "missing.domain@",
            "@missing.name",
            "spaces in@domain.com",
            "missing@tld.",
            ".dot@start.com",
            "dot@.end.com"
        ]
        for email in invalid_emails:
            form_data = {
                "first_name": "Anna",
                "last_name": "Muster",
                "email": email,
                "subject": "Kontakt",
                "message": "Hallo!",
                "privacy": "true"
            }
            status, result = validate_contact_form(form_data)
            assert status == "error"
            assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

class TestValidateContactFormPrivacy:
    def test_empty_privacy(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Hallo!",
            "privacy": ""
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_invalid_privacy_value(self):
        invalid_values = ["false", "True", "1", "0", "yes", "no"]
        for value in invalid_values:
            form_data = {
                "first_name": "Anna",
                "last_name": "Muster",
                "email": "anna@example.com",
                "subject": "Kontakt",
                "message": "Hallo!",
                "privacy": value
            }
            status, result = validate_contact_form(form_data)
            assert status == "error"
            assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

class TestValidateContactFormMultipleErrors:
    def test_multiple_empty_fields(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": ""
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_mixed_errors(self):
        form_data = {
            "first_name": "   ",
            "last_name": "Muster",
            "email": "invalid-email",
            "subject": "", 
            "message": "Hallo!",
            "privacy": "false"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

class TestValidateContactFormAdditionalFields:
    def test_ignores_additional_fields(self, valid_form_data):
        form_data = valid_form_data.copy()
        form_data["extra_field"] = "value"
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == valid_form_data
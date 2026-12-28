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
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

    def test_missing_all_fields(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_blank_fields(self):
        status, errors = validate_contact_form({
            "first_name": "",
            "last_name": "   ",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": ""
        })
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_invalid_email(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["email"] = "notanemail"
        status, errors = validate_contact_form(test_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_privacy(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["privacy"] = "false"
        status, errors = validate_contact_form(test_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_multiple_errors(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["first_name"] = ""
        test_data["email"] = "invalid"
        test_data["privacy"] = "no"
        status, errors = validate_contact_form(test_data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_extra_fields_ignored(self, valid_form_data):
        test_data = valid_form_data.copy()
        test_data["extra_field"] = "should be ignored"
        status, data = validate_contact_form(test_data)
        assert status == "ok"
        assert data == test_data

    def test_non_string_values(self):
        status, errors = validate_contact_form({
            "first_name": 123,
            "last_name": None,
            "email": ["a@b.com"],
            "subject": True,
            "message": {},
            "privacy": 1
        })
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_valid_email_formats(self, valid_form_data):
        valid_emails = [
            "simple@example.com",
            "very.common@example.com",
            "disposable.style.email.with+symbol@example.com",
            "other.email-with-hyphen@example.com",
            "fully-qualified-domain@example.com",
            "user.name+tag+sorting@example.com",
            "x@example.com",
            "example-indeed@strange-example.com",
            "admin@mailserver1",
            "example@s.example",
        ]
        
        for email in valid_emails:
            test_data = valid_form_data.copy()
            test_data["email"] = email
            status, _ = validate_contact_form(test_data)
            assert status == "ok"

    def test_invalid_email_formats(self, valid_form_data):
        invalid_emails = [
            "plainaddress",
            "@missingusername.com",
            "username@.com",
            ".username@example.com",
            "username@example..com",
            "username@example.com.",
            "username@.example.com",
            "username@example..com",
            "username@example_com",
            "username@example:com",
        ]
        
        for email in invalid_emails:
            test_data = valid_form_data.copy()
            test_data["email"] = email
            status, errors = validate_contact_form(test_data)
            assert status == "error"
            assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}
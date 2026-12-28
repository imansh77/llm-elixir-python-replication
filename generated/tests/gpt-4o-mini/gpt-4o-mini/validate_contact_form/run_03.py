import pytest
from implementation import validate_contact_form

class TestValidateContactForm:

    def test_valid_contact_form(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_missing_first_name(self):
        form_data = {
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name(self):
        form_data = {
            "first_name": "Anna",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_empty_email(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_format(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_missing_subject(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage."
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_invalid_privacy_value(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "false"
        }
        status, result = validate_contact_form(form_data)
        assert status == "error"
        assert result == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_multiple_field_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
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
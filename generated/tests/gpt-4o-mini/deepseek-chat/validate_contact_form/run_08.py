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

    def test_valid_contact_form(self, valid_data):
        result = validate_contact_form(valid_data)
        assert result == ("ok", valid_data)

    def test_missing_first_name(self):
        form_data = {
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        expected_error = {"first_name": "Bitte gib deinen Vornamen ein"}
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_missing_last_name(self):
        form_data = {
            "first_name": "John",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        expected_error = {"last_name": "Bitte gib deinen Nachnamen ein"}
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_missing_email(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        expected_error = {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_invalid_email_format(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        expected_error = {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_missing_subject(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "message": "Hallo!",
            "privacy": "true"
        }
        expected_error = {"subject": "Bitte gib einen Betreff ein"}
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_missing_message(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "privacy": "true"
        }
        expected_error = {"message": "Bitte gib eine Nachricht ein"}
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_missing_privacy(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!"
        }
        expected_error = {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_invalid_privacy(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }
        expected_error = {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_multiple_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        expected_error = {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
        result = validate_contact_form(form_data)
        assert result == ("error", expected_error)

    def test_extra_fields(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
            "extra_field": "should be ignored"
        }
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)
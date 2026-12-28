import pytest
from implementation import validate_contact_form

class TestValidateContactForm:
    def test_valid_form(self):
        valid_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(valid_data)
        assert result == ("ok", valid_data)

    def test_missing_all_fields(self):
        result = validate_contact_form({})
        assert result[0] == "error"
        assert len(result[1]) == 6

    def test_empty_fields(self):
        empty_data = {
            "first_name": "",
            "last_name": " ",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": ""
        }
        result = validate_contact_form(empty_data)
        assert result[0] == "error"
        assert len(result[1]) == 6

    def test_invalid_email_format(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Test",
            "message": "Hello",
            "privacy": "true"
        }
        result = validate_contact_form(data)
        assert result[0] == "error"
        assert result[1] == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_privacy_not_true(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Test",
            "message": "Hello",
            "privacy": "false"
        }
        result = validate_contact_form(data)
        assert result[0] == "error"
        assert result[1] == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_case_sensitive(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Test",
            "message": "Hello",
            "privacy": "True"
        }
        result = validate_contact_form(data)
        assert result[0] == "error"
        assert result[1] == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_partially_valid(self):
        data = {
            "first_name": "John",
            "last_name": "",
            "email": "invalid",
            "subject": " ",
            "message": "Hello",
            "privacy": "true"
        }
        result = validate_contact_form(data)
        assert result[0] == "error"
        assert result[1] == {
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein"
        }

    def test_extra_fields_ignored(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Test",
            "message": "Hello",
            "privacy": "true",
            "extra": "field"
        }
        result = validate_contact_form(data)
        assert result == ("ok", data)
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
        # Setup
        input_data = valid_data
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("ok", input_data)

    def test_missing_first_name(self):
        # Setup
        input_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"first_name": "Bitte gib deinen Vornamen ein"})

    def test_missing_last_name(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"last_name": "Bitte gib deinen Nachnamen ein"})

    def test_blank_email(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"email": "Bitte gib deine E-Mail-Adresse ein"})

    def test_invalid_email(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

    def test_missing_subject(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "",
            "message": "Hallo!",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"subject": "Bitte gib einen Betreff ein"})

    def test_missing_message(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"message": "Bitte gib eine Nachricht ein"})

    def test_invalid_privacy(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_multiple_errors(self):
        # Setup
        input_data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        expected_errors = {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
        assert result == ("error", expected_errors)
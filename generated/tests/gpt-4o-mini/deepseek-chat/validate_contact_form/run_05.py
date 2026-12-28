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
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"last_name": "Bitte gib deinen Nachnamen ein"})

    def test_missing_email(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

    def test_invalid_email_format(self):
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
            "message": "Hallo!",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"subject": "Bitte gib deinen Betreff ein"})

    def test_missing_message(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "privacy": "true"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"message": "Bitte gib deine Nachricht ein"})

    def test_missing_privacy(self):
        # Setup
        input_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!"
        }
        
        # Action
        result = validate_contact_form(input_data)
        
        # Verification
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_invalid_privacy_value(self):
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

    def test_multiple_field_errors(self):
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
            "subject": "Bitte gib deinen Betreff ein",
            "message": "Bitte gib deine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
        assert result == ("error", expected_errors)
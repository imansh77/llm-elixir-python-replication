# test_validate_contact_form.py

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
        # Arrange
        input_data = valid_data
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("ok", input_data)

    def test_missing_first_name(self):
        # Arrange
        input_data = {
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("error", {"first_name": "Bitte gib deinen Vornamen ein"})

    def test_missing_last_name(self):
        # Arrange
        input_data = {
            "first_name": "Anna",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("error", {"last_name": "Bitte gib deinen Nachnamen ein"})

    def test_missing_email(self):
        # Arrange
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("error", {"email": "Bitte gib deine E-Mail-Adresse ein"})

    def test_invalid_email_format(self):
        # Arrange
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

    def test_missing_subject(self):
        # Arrange
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("error", {"subject": "Bitte gib einen Betreff ein"})

    def test_missing_message(self):
        # Arrange
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "privacy": "true"
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("error", {"message": "Bitte gib eine Nachricht ein"})

    def test_missing_privacy(self):
        # Arrange
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage."
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_invalid_privacy_value(self):
        # Arrange
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "false"
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_multiple_errors(self):
        # Arrange
        input_data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        
        # Act
        result = validate_contact_form(input_data)
        
        # Assert
        expected_errors = {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
        assert result == ("error", expected_errors)
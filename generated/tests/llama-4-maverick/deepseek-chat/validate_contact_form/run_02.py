# test_implementation.py
import pytest
from implementation import validate_contact_form

def test_validate_contact_form_valid_input():
    valid_input = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, data = validate_contact_form(valid_input)
    assert result == "ok"
    assert data == valid_input

def test_validate_contact_form_missing_fields():
    input_data = {
        "first_name": "Anna",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert "last_name" in error_map
    assert error_map["last_name"] == "Bitte gib deinen Nachnamen ein"

def test_validate_contact_form_blank_fields():
    input_data = {
        "first_name": "",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert "first_name" in error_map
    assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"

def test_validate_contact_form_invalid_email():
    input_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "notanemail",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert "email" in error_map
    assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

def test_validate_contact_form_invalid_privacy():
    input_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert "privacy" in error_map
    assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

def test_validate_contact_form_multiple_errors():
    input_data = {
        "first_name": "",
        "last_name": "",
        "email": "notanemail",
        "subject": "",
        "message": "",
        "privacy": "false"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert len(error_map) == 6
    assert "first_name" in error_map
    assert "last_name" in error_map
    assert "email" in error_map
    assert "subject" in error_map
    assert "message" in error_map
    assert "privacy" in error_map

def test_validate_contact_form_whitespace_fields():
    input_data = {
        "first_name": "   ",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true"
    }
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert "first_name" in error_map
    assert error_map["first_name"] == "Bitte gib deinen Vornamen ein"

def test_validate_contact_form_unknown_fields_ignored():
    input_data = {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
        "unknown_field": "value"
    }
    result, data = validate_contact_form(input_data)
    assert result == "ok"
    assert data == input_data

def test_validate_contact_form_empty_dict():
    input_data = {}
    result, error_map = validate_contact_form(input_data)
    assert result == "error"
    assert len(error_map) == 6

class TestValidateContactFormEdgeCases:
    @pytest.mark.parametrize("email", ["", "   "])
    def test_validate_contact_form_empty_email(self, email):
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": email,
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result, error_map = validate_contact_form(input_data)
        assert result == "error"
        assert "email" in error_map
        assert error_map["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("privacy", ["true", "TRUE", "True", "true "])
    def test_validate_contact_form_privacy_exact_match(self, privacy):
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": privacy.strip()
        }
        if privacy.strip() == "true":
            result, data = validate_contact_form(input_data)
            assert result == "ok"
            assert data == input_data
        else:
            result, error_map = validate_contact_form(input_data)
            assert result == "error"
            assert "privacy" in error_map
            assert error_map["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
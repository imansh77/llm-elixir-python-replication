import pytest
from implementation import validate_contact_form

class TestValidateContactForm:
    # Happy Path Tests
    def test_valid_full_form_returns_ok_with_input_data(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)

    # Field Validation Tests
    def test_missing_first_name_returns_error(self):
        form_data = {
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert "first_name" in result[1]

    def test_blank_first_name_returns_error(self):
        form_data = {
            "first_name": "  ",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert "first_name" in result[1]

    def test_missing_email_returns_error(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert "email" in result[1]

    def test_invalid_email_format_returns_error(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert "email" in result[1]

    def test_valid_email_with_whitespace_passes(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "  anna@example.com  ",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)

    # Privacy Field Tests
    def test_missing_privacy_returns_error(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage."
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert "privacy" in result[1]

    def test_invalid_privacy_value_returns_error(self):
        for invalid_value in ["false", "TRUE", "1", "yes", ""]:
            form_data = {
                "first_name": "Anna",
                "last_name": "Muster",
                "email": "anna@example.com",
                "subject": "Kontakt",
                "message": "Ich habe eine Frage.",
                "privacy": invalid_value
            }
            result = validate_contact_form(form_data)
            assert result[0] == "error"
            assert "privacy" in result[1]

    # Multiple Error Tests
    def test_multiple_field_errors_return_all_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert len(result[1]) == 6
        for field in ["first_name", "last_name", "email", "subject", "message", "privacy"]:
            assert field in result[1]

    # Edge Cases
    def test_empty_form_returns_all_errors(self):
        form_data = {}
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert len(result[1]) == 6

    def test_extra_fields_are_ignored(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true",
            "extra_field": "should be ignored"
        }
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)

    def test_whitespace_only_fields_are_invalid(self):
        for field in ["first_name", "last_name", "email", "subject", "message"]:
            form_data = {
                "first_name": " " if field != "first_name" else "Anna",
                "last_name": " " if field != "last_name" else "Muster",
                "email": " " if field != "email" else "anna@example.com",
                "subject": " " if field != "subject" else "Kontakt",
                "message": " " if field != "message" else "Ich habe eine Frage.",
                "privacy": "true"
            }
            # Ensure all fields EXCEPT the current one in the loop are whitespace
            form_data[field] = "   "
            result = validate_contact_form(form_data)
            assert result[0] == "error"
            assert field in result[1]
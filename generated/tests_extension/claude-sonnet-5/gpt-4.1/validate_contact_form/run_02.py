import pytest
from implementation import validate_contact_form


class TestValidateContactFormSuccess:
    """Tests for successful validation scenarios."""

    def test_valid_form_returns_ok(self):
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

    def test_valid_form_returns_same_dict_instance(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result is form_data

    def test_valid_form_with_extra_unknown_fields_ignored(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true",
            "extra_field": "should be ignored",
            "another": "12345"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
        form_data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster  ",
            "email": "  anna@example.com  ",
            "subject": "  Kontakt  ",
            "message": "  Ich habe eine Frage.  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_email_formats(self):
        valid_emails = [
            "simple@example.com",
            "user.name@example.co.uk",
            "user+tag@example.org",
            "user_name@sub.example.com",
            "a@b.co"
        ]
        for email in valid_emails:
            form_data = {
                "first_name": "Anna",
                "last_name": "Muster",
                "email": email,
                "subject": "Kontakt",
                "message": "Hallo",
                "privacy": "true"
            }
            status, result = validate_contact_form(form_data)
            assert status == "ok", f"Email {email} should be valid"


class TestValidateContactFormMissingFields:
    """Tests for missing required fields."""

    def test_completely_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_only(self):
        form_data = {
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self):
        form_data = {
            "first_name": "John",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_missing_subject_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormBlankFields:
    """Tests for blank (empty string or whitespace-only) fields."""

    def test_blank_first_name(self):
        form_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self):
        form_data = {
            "first_name": "   ",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self):
        form_data = {
            "first_name": "John",
            "last_name": "\t\n  ",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_blank_email_shows_blank_message_not_invalid(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_whitespace_only_email_shows_blank_message(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "    ",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib deine E-Mail-Adresse ein"}

    def test_blank_subject(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_blank_message(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}


class TestValidateContactFormInvalidEmail:
    """Tests for invalid (non-blank) email formats."""

    def test_email_without_at_symbol(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_without_domain_dot(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user@example",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_spaces(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user name@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_multiple_at_symbols(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user@@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_local_part(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_domain_part(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user@.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_no_tld(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "user@examplecom",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormPrivacy:
    """Tests for the privacy field edge cases."""

    def test_privacy_capitalized_true_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "True"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_false_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": ""
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_numeric_string_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "1"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_whitespace_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": " true "
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_passes(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    """Tests for scenarios with multiple simultaneous errors."""

    def test_all_fields_missing_produces_all_error_keys(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        expected_keys = {"first_name", "last_name", "email", "subject", "message", "privacy"}
        assert set(errors.keys()) == expected_keys

    def test_partial_fields_missing_from_spec_example(self):
        status, errors = validate_contact_form({"first_name": "", "privacy": "true"})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email_and_privacy_from_spec_example(self):
        status, errors = validate_contact_form({"email": "notanemail", "privacy": "false"})
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_two_fields_valid_rest_invalid(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "",
            "email": "invalidemail",
            "subject": "",
            "message": "Valid message",
            "privacy": "false"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "first
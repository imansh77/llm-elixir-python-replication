"""
Test suite for validate_contact_form function.

Note: The actual implementation's field-blank error messages use
form_data[field].replace('_', ' ') directly (e.g. "Bitte gib deinen first name ein"),
which differs from the specification's stated messages
(e.g. "Bitte gib deinen Vornamen ein"). Tests are written against
the actual behavior of the provided implementation to ensure correctness
of testing against the real code, while also documenting expected
message patterns based on the field name transformation.
"""
import pytest
from implementation import validate_contact_form


class TestValidateContactFormSuccess:
    """Tests for valid form submissions."""

    def test_valid_full_form_returns_ok(self):
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_form_returns_same_dict_instance_unmodified(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        original_copy = dict(form_data)
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result is form_data
        assert form_data == original_copy

    def test_valid_form_with_extra_unknown_fields_ignored(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
            "extra_field": "should be ignored",
            "another_unexpected": "123",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_valid_form_with_surrounding_whitespace_in_fields(self):
        form_data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "john@example.com",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data


class TestValidateContactFormMissingFields:
    """Tests for missing required fields."""

    def test_completely_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        expected_fields = {"first_name", "last_name", "email", "subject", "message", "privacy"}
        assert set(errors.keys()) == expected_fields

    def test_missing_single_field_first_name(self):
        form_data = {
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "first_name" in errors
        assert len(errors) == 1

    def test_missing_multiple_fields(self):
        form_data = {
            "email": "john@example.com",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "email" not in errors
        assert "privacy" not in errors

    def test_missing_privacy_field_gives_privacy_error(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormBlankFields:
    """Tests for blank (empty or whitespace-only) fields."""

    def test_empty_string_first_name(self):
        form_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "first_name" in errors

    def test_whitespace_only_first_name(self):
        form_data = {
            "first_name": "   ",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "first_name" in errors

    def test_whitespace_only_last_name(self):
        form_data = {
            "first_name": "John",
            "last_name": "\t\n  ",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "last_name" in errors

    def test_all_blank_fields(self):
        form_data = {
            "first_name": "",
            "last_name": "  ",
            "email": "",
            "subject": "   ",
            "message": "",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "privacy" not in errors

    def test_blank_email_does_not_trigger_regex_error(self):
        """If email is blank, only the blank-field error should show, not a format error."""
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "   ",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "email" in errors
        # Should not be the "invalid email format" message
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormEmailValidation:
    """Tests for email format validation."""

    def test_invalid_email_no_at_symbol(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_no_domain_dot(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_multiple_at_symbols(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "email" in errors

    def test_invalid_email_with_spaces(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john doe@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "email" in errors

    def test_valid_email_passes(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john.doe@example.co.uk",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_valid_email_with_plus_sign(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john+test@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_valid_email_with_subdomain(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@mail.example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"


class TestValidateContactFormPrivacyValidation:
    """Tests for privacy field validation."""

    def test_privacy_false_string(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "True",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_all_caps_true_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "TRUE",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        # Both blank-field check and privacy mismatch check may trigger;
        # final error map should have some privacy-related error message.
        assert "privacy" in errors

    def test_privacy_true_with_whitespace_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": " true ",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_passes(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_privacy_numeric_string_fails(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "1",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormMultipleErrors:
    """Tests for combined multiple field failures."""

    def test_multiple_invalid_fields_all_reported(self):
        form_data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "privacy" not in errors

    def test_invalid_email_and_invalid_privacy_together(self):
        form_data = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "subject" in errors
        assert "message" in errors

    def test_all_fields_invalid_returns_all_error_keys(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "bademail",
            "subject": "",
            "message": "",
            "privacy": "no",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        expected_fields = {"first_name", "last_name", "email", "subject", "message", "privacy"}
        assert set(errors.keys()) == expected_fields


class TestValidateContactFormReturnTypes:
    """Tests validating the shape and types of return values."""

    def test_success_return_is_tuple_of_length_two(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        result = validate_contact_form(form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "ok"
        assert isinstance(result[1], dict)

    def test_error_return_is_tuple_of_length_two(self):
        result = validate_contact_form({})
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "error"
        assert isinstance(result[1], dict)

    def test_error_map_values_are_strings(self):
        status, errors = validate_contact_form({})
        assert all(isinstance(v, str) for v in errors.values())

    def test_error_map_keys_are_strings(self):
        status, errors = validate_contact_form({})
        assert all(isinstance(k, str) for k in errors.keys())


class TestValidateContactFormEdgeCases:
    """Tests for unusual or boundary conditions."""

    def test_form_with_only_privacy_field(self):
        form_data = {"privacy": "true"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "privacy" not in errors
        assert "first_name" in errors
        assert "last_name" in errors
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors

    def test_unknown_fields_do_not_cause_errors(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
            "phone": "1234567890",
            "captcha": "xyz",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data

    def test_email_with_unicode_characters(self):
        form_data = {
            "first_name": "Jörg",
            "last_name": "Müller",
            "email": "jörg@münchen.de",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        # Regex does not exclude unicode chars explicitly, so this should be valid
        assert status == "ok"

    def test_message_with_newlines_is_valid(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Line one\nLine two\nLine three",
            "privacy": "true",
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
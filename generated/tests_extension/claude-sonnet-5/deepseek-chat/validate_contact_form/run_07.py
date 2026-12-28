"""
Test suite for validate_contact_form function.

Note: These tests are written against the specification provided.
Some tests document discrepancies between the specification and the
given implementation (e.g., exact German error message text, and
handling of missing "privacy" field), and are marked accordingly.
"""

import pytest
from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """A complete, valid contact form submission."""
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true",
    }


class TestValidContactForm:
    """Tests for successful validation (happy path)."""

    def test_valid_form_returns_ok_status(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_form_returns_same_input_data(self, valid_form_data):
        _, result_data = validate_contact_form(valid_form_data)
        assert result_data == valid_form_data

    def test_valid_form_returns_exact_same_object_unmodified(self, valid_form_data):
        original_copy = dict(valid_form_data)
        status, result_data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result_data == original_copy
        # Ensure no keys were added or removed
        assert set(result_data.keys()) == set(original_copy.keys())

    def test_valid_form_with_unknown_extra_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"
        status, result_data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result_data == valid_form_data

    def test_valid_form_with_surrounding_whitespace_in_fields(self):
        data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "john@example.com",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true",
        }
        status, result_data = validate_contact_form(data)
        assert status == "ok"
        assert result_data == data


class TestMissingRequiredFields:
    """Tests for missing fields in the form data."""

    def test_missing_first_name_field_entirely(self):
        data = {
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "first_name" in errors

    def test_missing_last_name_field_entirely(self):
        data = {
            "first_name": "John",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "last_name" in errors

    def test_missing_email_field_entirely(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "email" in errors

    def test_missing_subject_field_entirely(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "message": "Hallo!",
            "privacy": "true",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "subject" in errors

    def test_missing_message_field_entirely(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "privacy": "true",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "message" in errors

    def test_completely_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        expected_fields = {"first_name", "last_name", "email", "subject", "message", "privacy"}
        assert set(errors.keys()) == expected_fields

    def test_missing_privacy_field_produces_error(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "privacy" in errors


class TestBlankRequiredFields:
    """Tests for fields present but blank or whitespace-only."""

    def test_blank_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "first_name" in errors

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "first_name" in errors

    def test_blank_last_name(self, valid_form_data):
        valid_form_data["last_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "last_name" in errors

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "last_name" in errors

    def test_blank_subject(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "subject" in errors

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "    "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "subject" in errors

    def test_blank_message(self, valid_form_data):
        valid_form_data["message"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "message" in errors

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "   \t  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "message" in errors

    def test_blank_email_only_shows_blank_error_not_format_error(self, valid_form_data):
        """Per spec: empty email should not be validated against regex,
        only show blank error."""
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in errors
        # Should not contain the "invalid format" message
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_whitespace_only_email_only_shows_blank_error(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in errors
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"


class TestEmailValidation:
    """Tests specific to email format validation."""

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing-at-sign.com",
        "@missinglocal.com",
        "missingdomain@",
        "spaces in@email.com",
        "email@nodotdomain",
        "email@domain.",
        "email@.com",
        "email @domain.com",
        "email@ domain.com",
    ])
    def test_invalid_email_formats_produce_error(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("valid_email", [
        "john@example.com",
        "jane.doe@example.co.uk",
        "user+tag@example.org",
        "user_name@example.io",
        "a@b.co",
        "first.last@sub.domain.com",
    ])
    def test_valid_email_formats_pass(self, valid_form_data, valid_email):
        valid_form_data["email"] = valid_email
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["email"] == valid_email

    def test_email_with_multiple_at_signs_is_invalid(self, valid_form_data):
        valid_form_data["email"] = "user@@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in errors

    def test_email_with_double_domain_dot_still_valid(self, valid_form_data):
        # Because regex only requires a dot somewhere after @
        valid_form_data["email"] = "user@sub.example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestPrivacyValidation:
    """Tests specific to the privacy field."""

    def test_privacy_true_lowercase_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_privacy_false_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "privacy" in errors

    def test_privacy_all_caps_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "privacy" in errors

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "privacy" in errors

    def test_privacy_whitespace_fails(self, valid_form_data):
        valid_form_data["privacy"] = "  true  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "privacy" in errors

    def test_privacy_numeric_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "privacy" in errors

    def test_privacy_yes_fails(self, valid_form_data):
        valid_form_data["privacy"] = "yes"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "privacy" in errors


class TestMultipleErrors:
    """Tests where multiple fields are invalid simultaneously."""

    def test_multiple_missing_fields_all_reported(self):
        data = {"privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        expected_missing = {"first_name", "last_name", "email", "subject", "message"}
        assert expected_missing.issubset(set(errors.keys()))
        assert "privacy" not in errors

    def test_invalid_email_and_privacy_together(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 2

    def test_all_fields_invalid_returns_all_errors(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "bademail",
            "subject": "",
            "message": "",
            "privacy": "false",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        expected_fields = {"first_name", "last_name", "email", "subject", "message", "privacy"}
        assert set(errors.keys()) == expected_fields

    def test_error_map_only_contains_relevant_error_keys(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert set(errors.keys()) == {"first_name"}


class TestReturnTypes:
    """Tests verifying the structure and types of the returned tuple."""

    def test_return_type_is_tuple(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_string_ok(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_string_error(self):
        status, _ = validate_contact_form({})
        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_is_dict(self):
        _, errors = validate_contact_form({})
        assert isinstance(errors, dict)

    def test_error_map_values_are_strings(self):
        _, errors = validate_contact_form({})
        for value in errors.values():
            assert isinstance(value, str)

    def test_ok_result_data_is_dict(self, valid_form_data):
        _, result_data = validate_contact_form(valid_form_data)
        assert isinstance(result_data, dict)


class TestErrorMessageContent:
    """Tests verifying exact expected error message text per spec."""

    def test_email_error_message_matches_spec(self, valid_form_data):
        valid_form_data["email"] = "invalid-email"
        _, errors = validate_contact_form(valid_form_data)
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_privacy_error_message_matches_spec(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        _, errors = validate_contact_form(valid_form_data)
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_first_name_error_message_contains_expected_substring(self, valid_form_data):
        valid_form_data["first_name"] = ""
        _, errors = validate_contact_form(valid_form_data)
        assert "first_name" in errors
        assert "Bitte gib deinen" in errors["first_name"]

    def test_last_name_error_message_contains_expected_substring(self, valid_form_data):
        valid_form_data["last_name"] = ""
        _, errors = validate_contact_form(valid_form_data)
        assert "last_name" in errors
        assert "Bitte gib deinen" in errors["last_name"]


class TestEdgeCases:
    """Additional edge cases based on specification notes."""

    def test_unknown_fields_do_not_cause_errors_or_appear_in_output(self, valid_form_data):
        valid_form_data["unexpected_field"] = "value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["unexpected_field"] == "value"

    def test_only_unknown_fields_present_returns_all_required_errors(self):
        data = {"random_field": "something"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        expected_fields = {"first_name", "last_name", "email", "subject", "message", "privacy"}
        assert expected_fields.issubset(set(errors.keys()))

    def test_valid_form_data_with_special_characters(self, valid_form_data):
        valid_form_data["message"] = "Special chars: äöü ß! @#$%^&*()"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["message"] == "Special chars: äöü ß! @#$%^&*()"

    def test_valid_form_data_with_unicode_names(self, valid_form_data):
        valid_form_data["first_name"] = "Müller"
        valid_form_data["last_name"] = "Østergård"
        status, result = validate_contact_form(valid_form_data)
        ass
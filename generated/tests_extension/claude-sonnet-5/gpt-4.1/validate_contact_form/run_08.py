"""
Comprehensive pytest test cases for validate_contact_form implementation.
"""
import pytest
from implementation import validate_contact_form


VALID_FORM = {
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "subject": "Frage",
    "message": "Hallo!",
    "privacy": "true"
}


class TestValidateContactFormSuccess:
    """Tests for successful validation scenarios."""

    def test_valid_form_returns_ok_and_input_data(self):
        status, data = validate_contact_form(VALID_FORM)
        assert status == "ok"
        assert data == VALID_FORM

    def test_valid_form_returns_same_object_reference(self):
        status, data = validate_contact_form(VALID_FORM)
        assert status == "ok"
        assert data is VALID_FORM

    def test_valid_form_with_extra_unknown_fields_ignored(self):
        form = dict(VALID_FORM)
        form["extra_field"] = "should be ignored"
        status, data = validate_contact_form(form)
        assert status == "ok"
        assert data == form

    def test_valid_form_with_various_valid_emails(self):
        emails = [
            "a@b.co",
            "user.name@example.com",
            "user+tag@example.co.uk",
            "user_name@sub.example.com",
        ]
        for email in emails:
            form = dict(VALID_FORM)
            form["email"] = email
            status, data = validate_contact_form(form)
            assert status == "ok", f"Expected ok for email: {email}"

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
        form = dict(VALID_FORM)
        form["first_name"] = "  John  "
        form["message"] = "  Hallo!  "
        status, data = validate_contact_form(form)
        assert status == "ok"
        assert data == form


class TestValidateContactFormMissingFields:
    """Tests for missing required fields."""

    def test_empty_dict_returns_error_with_all_fields(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        expected_keys = {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }
        assert set(errors.keys()) == expected_keys

    def test_missing_first_name_only(self):
        form = dict(VALID_FORM)
        del form["first_name"]
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert "last_name" not in errors
        assert "email" not in errors

    def test_missing_last_name_only(self):
        form = dict(VALID_FORM)
        del form["last_name"]
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email_only(self):
        form = dict(VALID_FORM)
        del form["email"]
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_missing_subject_only(self):
        form = dict(VALID_FORM)
        del form["subject"]
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message_only(self):
        form = dict(VALID_FORM)
        del form["message"]
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_missing_privacy_only(self):
        form = dict(VALID_FORM)
        del form["privacy"]
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormBlankFields:
    """Tests for blank / whitespace-only fields."""

    def test_blank_first_name(self):
        form = dict(VALID_FORM)
        form["first_name"] = ""
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_first_name(self):
        form = dict(VALID_FORM)
        form["first_name"] = "   "
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_last_name(self):
        form = dict(VALID_FORM)
        form["last_name"] = "\t\n"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_blank_email(self):
        form = dict(VALID_FORM)
        form["email"] = ""
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_whitespace_only_email_not_checked_against_regex(self):
        form = dict(VALID_FORM)
        form["email"] = "   "
        status, errors = validate_contact_form(form)
        assert status == "error"
        # Should show blank error, not regex-invalid error (same message here,
        # but ensures only one error entry for email)
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_blank_subject(self):
        form = dict(VALID_FORM)
        form["subject"] = ""
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_blank_message(self):
        form = dict(VALID_FORM)
        form["message"] = ""
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_whitespace_only_message(self):
        form = dict(VALID_FORM)
        form["message"] = "     "
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestValidateContactFormEmailFormat:
    """Tests for email format validation."""

    def test_invalid_email_no_at_symbol(self):
        form = dict(VALID_FORM)
        form["email"] = "notanemail"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_no_domain(self):
        form = dict(VALID_FORM)
        form["email"] = "user@"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_no_dot_in_domain(self):
        form = dict(VALID_FORM)
        form["email"] = "user@example"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self):
        form = dict(VALID_FORM)
        form["email"] = "user name@example.com"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_multiple_at_symbols(self):
        form = dict(VALID_FORM)
        form["email"] = "user@@example.com"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_local_part(self):
        form = dict(VALID_FORM)
        form["email"] = "@example.com"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_valid_email_passes(self):
        form = dict(VALID_FORM)
        form["email"] = "valid.email@example.com"
        status, data = validate_contact_form(form)
        assert status == "ok"


class TestValidateContactFormPrivacy:
    """Tests for the privacy field validation."""

    def test_privacy_false_string(self):
        form = dict(VALID_FORM)
        form["privacy"] = "false"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true_fails(self):
        form = dict(VALID_FORM)
        form["privacy"] = "True"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_uppercase_true_fails(self):
        form = dict(VALID_FORM)
        form["privacy"] = "TRUE"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string_fails(self):
        form = dict(VALID_FORM)
        form["privacy"] = ""
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_with_whitespace_fails(self):
        form = dict(VALID_FORM)
        form["privacy"] = " true "
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_numeric_string_fails(self):
        form = dict(VALID_FORM)
        form["privacy"] = "1"
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_passes(self):
        form = dict(VALID_FORM)
        form["privacy"] = "true"
        status, data = validate_contact_form(form)
        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_multiple_missing_fields_all_reported(self):
        form = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email_and_privacy_together(self):
        form = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_all_fields_invalid(self):
        form = {
            "first_name": "   ",
            "last_name": "",
            "email": "bad-email",
            "subject": "",
            "message": "   ",
            "privacy": "no"
        }
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert len(errors) == 6
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormReturnTypes:
    """Tests verifying return types and structures."""

    def test_success_returns_tuple(self):
        result = validate_contact_form(VALID_FORM)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple(self):
        result = validate_contact_form({})
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_string_ok(self):
        status, _ = validate_contact_form(VALID_FORM)
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_string_error(self):
        status, _ = validate_contact_form({})
        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_is_dict_of_strings(self):
        _, errors = validate_contact_form({})
        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)

    def test_error_map_keys_are_valid_field_names(self):
        _, errors = validate_contact_form({})
        valid_fields = {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }
        assert set(errors.keys()).issubset(valid_fields)


class TestValidateContactFormDoesNotMutateInput:
    """Tests to confirm the function does not modify input data."""

    def test_input_not_mutated_on_success(self):
        form = dict(VALID_FORM)
        form_copy = dict(form)
        validate_contact_form(form)
        assert form == form_copy

    def test_input_not_mutated_on_error(self):
        form = {"first_name": "", "privacy": "false"}
        form_copy = dict(form)
        validate_contact_form(form)
        assert form == form_copy
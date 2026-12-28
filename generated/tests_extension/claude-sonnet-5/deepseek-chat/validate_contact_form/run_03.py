"""
Comprehensive pytest test suite for validate_contact_form.

The implementation under test is expected to live in `implementation.py`
in the same directory as this test file.
"""

import pytest
from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """A fully valid form data dict."""
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true",
    }


class TestValidContactForm:
    """Tests for the happy path (valid input)."""

    def test_valid_form_returns_ok(self, valid_form_data):
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

    def test_valid_form_returns_same_object(self, valid_form_data):
        """Ensure input_data is returned unmodified (same content, no transformation)."""
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data is valid_form_data

    def test_valid_form_with_unicode_names(self, valid_form_data):
        valid_form_data["first_name"] = "Jöhn"
        valid_form_data["last_name"] = "Müller"
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

    def test_valid_form_with_extra_unknown_fields(self, valid_form_data):
        valid_form_data["extra_field"] = "ignored"
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

    def test_valid_form_with_surrounding_whitespace_in_fields(self, valid_form_data):
        """Fields with surrounding whitespace but non-blank content should be valid."""
        valid_form_data["first_name"] = "  John  "
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data


class TestMissingFields:
    """Tests for missing required fields."""

    def test_completely_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy_only(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestBlankFields:
    """Tests for blank (empty or whitespace-only) fields."""

    def test_blank_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_blank_email(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_whitespace_only_email_not_regex_checked(self, valid_form_data):
        """Whitespace-only email should give blank error, not regex mismatch (same message either way)."""
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_blank_subject(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_blank_message(self, valid_form_data):
        valid_form_data["message"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_blank_privacy(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestEmailValidation:
    """Tests specific to email format validation."""

    @pytest.mark.parametrize(
        "invalid_email",
        [
            "notanemail",
            "missing_domain@",
            "@missingusername.com",
            "no_at_symbol.com",
            "double@@example.com",
            "spaces in@example.com",
            "user@domain",  # no TLD
            "user@.com",
            "user@domain.",
        ],
    )
    def test_invalid_email_formats(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    @pytest.mark.parametrize(
        "valid_email",
        [
            "john@example.com",
            "jane.doe@example.co.uk",
            "user+tag@example.io",
            "a@b.co",
            "first.last@sub.domain.com",
        ],
    )
    def test_valid_email_formats(self, valid_form_data, valid_email):
        valid_form_data["email"] = valid_email
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data["email"] == valid_email

    def test_email_with_leading_trailing_whitespace_fails_regex(self, valid_form_data):
        """Email is not stripped before regex check, so whitespace around a valid email fails regex."""
        valid_form_data["email"] = "  john@example.com  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestPrivacyValidation:
    """Tests specific to the privacy agreement field."""

    @pytest.mark.parametrize(
        "invalid_privacy",
        ["True", "TRUE", "false", "1", "yes", " true", "true ", "truee"],
    )
    def test_privacy_must_be_exact_string_true(self, valid_form_data, invalid_privacy):
        valid_form_data["privacy"] = invalid_privacy
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data["privacy"] == "true"


class TestMultipleErrors:
    """Tests for scenarios with multiple invalid fields simultaneously."""

    def test_multiple_fields_invalid_returns_all_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Betreff",
            "message": "",
            "privacy": "false",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_all_fields_blank_returns_all_errors(self):
        form_data = {
            "first_name": "   ",
            "last_name": "",
            "email": "",
            "subject": " ",
            "message": "",
            "privacy": "",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert len(errors) == 6
        assert set(errors.keys()) == {
            "first_name",
            "last_name",
            "email",
            "subject",
            "message",
            "privacy",
        }

    def test_example_from_spec_first_name_blank(self):
        status, errors = validate_contact_form({"first_name": "", "privacy": "true"})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_example_from_spec_invalid_email_and_privacy(self):
        status, errors = validate_contact_form(
            {"email": "notanemail", "privacy": "false"}
        )
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestUnknownFieldsIgnored:
    """Tests to ensure unknown fields do not affect validation outcome."""

    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["phone_number"] = "12345"
        valid_form_data["unexpected"] = ""
        status, data = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert data == valid_form_data

    def test_unknown_fields_ignored_even_with_other_errors(self):
        form_data = {
            "first_name": "",
            "unexpected_field": "value",
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert "unexpected_field" not in errors


class TestReturnTypeStructure:
    """Tests to ensure the general shape of the return value is correct."""

    def test_success_returns_tuple_of_length_two(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_returns_tuple_of_length_two(self):
        result = validate_contact_form({})
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_status_is_ok_string(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_status_is_error_string(self):
        status, _ = validate_contact_form({})
        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_values_are_strings(self):
        _, errors = validate_contact_form({})
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)
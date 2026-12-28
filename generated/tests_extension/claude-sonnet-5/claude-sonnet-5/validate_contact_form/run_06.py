"""Comprehensive pytest test suite for validate_contact_form."""
import pytest

from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """Return a valid contact form data dict."""
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true",
    }


class TestValidContactForm:
    """Tests for successful validation scenarios."""

    def test_valid_form_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_form_returns_same_input_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert result == valid_form_data

    def test_valid_form_returns_exact_same_object(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert result is valid_form_data

    def test_valid_form_with_extra_unknown_fields(self, valid_form_data):
        valid_form_data["unknown_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_surrounding_whitespace_in_fields(self):
        data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "  john@example.com  ",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true",
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestMissingFields:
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

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert "last_name" not in errors
        assert "email" not in errors

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_missing_privacy_only(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestBlankFields:
    """Tests for blank (empty or whitespace-only) fields."""

    def test_empty_string_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_empty_string_email(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_whitespace_only_email_shows_blank_message_not_invalid(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_empty_string_subject(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_empty_string_message(self, valid_form_data):
        valid_form_data["message"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_all_fields_blank(self):
        data = {
            "first_name": "",
            "last_name": "  ",
            "email": "",
            "subject": "\t",
            "message": "\n",
            "privacy": "",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert len(errors) == 6


class TestEmailValidation:
    """Tests for email format validation."""

    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain_dot(self, valid_form_data):
        valid_form_data["email"] = "john@examplecom"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "john doe@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "john@doe@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_valid_email_passes(self, valid_form_data):
        valid_form_data["email"] = "valid.email+tag@sub.example.co.uk"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_trimmed_whitespace(self, valid_form_data):
        valid_form_data["email"] = "  john@example.com  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_email_without_at_and_dot(self, valid_form_data):
        valid_form_data["email"] = "justastring"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestPrivacyValidation:
    """Tests for privacy agreement validation."""

    def test_privacy_true_string_passes(self, valid_form_data):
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
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_all_caps_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_with_whitespace_fails(self, valid_form_data):
        valid_form_data["privacy"] = " true "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_numeric_one_fails(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_missing_fails(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation errors."""

    def test_multiple_blank_fields_report_all_errors(self):
        data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email_and_invalid_privacy(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Test",
            "message": "Test message",
            "privacy": "false",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 2

    def test_all_fields_invalid_returns_six_errors(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "bad-email",
            "subject": "",
            "message": "",
            "privacy": "no",
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert len(errors) == 6
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestNonStringValues:
    """Tests for non-string field values."""

    def test_none_first_name_is_treated_as_blank(self, valid_form_data):
        valid_form_data["first_name"] = None
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_integer_email_is_treated_as_blank(self, valid_form_data):
        valid_form_data["email"] = 12345
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_none_message_is_treated_as_blank(self, valid_form_data):
        valid_form_data["message"] = None
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestReturnStructure:
    """Tests validating the structure and type of returned values."""

    def test_success_return_is_tuple_of_length_two(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_is_tuple_of_length_two(self):
        result = validate_contact_form({})
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_success_first_element_is_ok_string(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert isinstance(status, str)

    def test_error_first_element_is_error_string(self):
        status, _ = validate_contact_form({})
        assert status == "error"
        assert isinstance(status, str)

    def test_error_map_is_dict_with_string_values(self):
        _, errors = validate_contact_form({})
        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)

    def test_error_map_does_not_contain_unknown_fields(self):
        data = {"unknown_field": "value"}
        _, errors = validate_contact_form(data)
        assert "unknown_field" not in errors


class TestUnknownFields:
    """Tests ensuring unknown fields are ignored during validation."""

    def test_unknown_fields_ignored_on_success(self, valid_form_data):
        valid_form_data["extra_field"] = "ignored"
        valid_form_data["another_extra"] = 42
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["extra_field"] == "ignored"

    def test_unknown_fields_ignored_on_failure(self):
        data = {"unwanted": "data", "privacy": "false"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "unwanted" not in errors
        assert "privacy" in errors
import pytest
from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """Fixture providing a complete, valid form submission."""
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }


class TestValidateContactFormSuccess:
    """Tests for successful validation scenarios."""

    def test_valid_form_returns_ok_status(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_form_returns_same_input_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert result == valid_form_data

    def test_valid_form_returns_exact_same_object(self, valid_form_data):
        # Ensure the input dict is not modified or copied differently
        status, result = validate_contact_form(valid_form_data)
        assert result is valid_form_data

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_whitespace_padded_values(self):
        form_data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "john@example.com",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data


class TestValidateContactFormMissingFields:
    """Tests for missing required fields."""

    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_returns_error(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_missing_last_name_returns_error(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email_returns_error(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert "email" in errors

    def test_missing_subject_returns_error(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message_returns_error(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_missing_privacy_returns_error(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_multiple_fields_returns_multiple_errors(self):
        form_data = {"privacy": "true"}
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert len(errors) == 5
        assert "first_name" in errors
        assert "last_name" in errors
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "privacy" not in errors


class TestValidateContactFormBlankFields:
    """Tests for blank/whitespace-only field values."""

    def test_blank_first_name_returns_error(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_first_name_returns_error(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_blank_last_name_returns_error(self, valid_form_data):
        valid_form_data["last_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_whitespace_only_last_name_returns_error(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_blank_email_returns_blank_error_not_format_error(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        # Should show blank message, not invalid-format message
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_whitespace_only_email_returns_blank_error(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_blank_subject_returns_error(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_whitespace_only_subject_returns_error(self, valid_form_data):
        valid_form_data["subject"] = "    "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_blank_message_returns_error(self, valid_form_data):
        valid_form_data["message"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_whitespace_only_message_returns_error(self, valid_form_data):
        valid_form_data["message"] = "\n\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestValidateContactFormEmailValidation:
    """Tests for email format validation."""

    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_domain(self, valid_form_data):
        valid_form_data["email"] = "john@"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_invalid_email_missing_dot(self, valid_form_data):
        valid_form_data["email"] = "john@example"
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

    def test_invalid_email_no_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_valid_email_simple_format(self, valid_form_data):
        valid_form_data["email"] = "a@b.co"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_subdomain(self, valid_form_data):
        valid_form_data["email"] = "john@mail.example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_plus_sign(self, valid_form_data):
        valid_form_data["email"] = "john+test@example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_dots_in_local_part(self, valid_form_data):
        valid_form_data["email"] = "john.doe@example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidateContactFormPrivacyValidation:
    """Tests for the privacy field validation."""

    def test_privacy_false_string_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_all_caps_true_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_empty_string_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_numeric_one_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_true_with_trailing_space_returns_error(self, valid_form_data):
        valid_form_data["privacy"] = "true "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_multiple_blank_fields_all_reported(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        status, errors = validate_contact_form(form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 6

    def test_partial_errors_only_show_failing_fields(self, valid_form_data):
        valid_form_data["first_name"] = ""
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert len(errors) == 2
        assert "first_name" in errors
        assert "privacy" in errors
        assert "last_name" not in errors
        assert "email" not in errors
        assert "subject" not in errors
        assert "message" not in errors

    def test_example_from_spec_first_name_blank(self):
        status, errors = validate_contact_form({"first_name": "", "privacy": "true"})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "privacy" not in errors

    def test_example_from_spec_invalid_email_and_privacy(self):
        status, errors = validate_contact_form({"email": "notanemail", "privacy": "false"})
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "subject" in errors
        assert "message" in errors

    def test_example_from_spec_valid_form(self):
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


class TestValidateContactFormReturnType:
    """Tests confirming the structure of returned tuples."""

    def test_returns_tuple(self, valid_form_data):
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

    def test_error_map_is_dict_with_string_values(self):
        _, errors = validate_contact_form({})
        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)

    def test_ok_result_is_dict(self, valid_form_data):
        _, result = validate_contact_form(valid_form_data)
        assert isinstance(result, dict)


class TestValidateContactFormEdgeCases:
    """Tests for additional edge cases."""

    def test_
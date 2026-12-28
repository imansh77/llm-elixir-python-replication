import pytest
from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """Provides a complete, valid form data dict."""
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
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_form_returns_same_input_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert result == valid_form_data

    def test_valid_form_returns_exact_same_object(self, valid_form_data):
        """Ensure the input dict is not modified or transformed."""
        status, result = validate_contact_form(valid_form_data)
        assert result is valid_form_data

    def test_valid_form_with_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["unexpected_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
        data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "john@example.com",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


class TestValidateContactFormMissingFields:
    """Tests for missing required fields."""

    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert "last_name" not in errors

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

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


class TestValidateContactFormBlankFields:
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

    def test_empty_string_last_name(self, valid_form_data):
        valid_form_data["last_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_empty_string_subject(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "    "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_empty_string_message(self, valid_form_data):
        valid_form_data["message"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "\n\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_whitespace_only_email_shows_blank_error_not_format_error(self, valid_form_data):
        """Blank email (even with whitespace) should only show blank error."""
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormEmailValidation:
    """Tests specific to email format validation."""

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing.domain@",
        "@missingusername.com",
        "no-at-symbol.com",
        "double@@example.com",
        "spaces in@example.com",
        "trailing.dot@example.",
        "no.dot@examplecom",
        "user@.com",
    ])
    def test_invalid_email_formats_return_error(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("valid_email", [
        "john@example.com",
        "jane.doe@sub.example.co.uk",
        "user+tag@example.org",
        "a@b.co",
        "first.last@company-name.com",
    ])
    def test_valid_email_formats_pass(self, valid_form_data, valid_email):
        valid_form_data["email"] = valid_email
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["email"] == valid_email

    def test_email_with_surrounding_whitespace_but_valid_format(self, valid_form_data):
        """Email with whitespace that trims to valid format should pass."""
        valid_form_data["email"] = "  john@example.com  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "johnexample.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_missing_dot_in_domain(self, valid_form_data):
        valid_form_data["email"] = "john@examplecom"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormPrivacyValidation:
    """Tests specific to the privacy field's strict matching requirement."""

    def test_privacy_exact_string_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    @pytest.mark.parametrize("invalid_privacy_value", [
        "True",
        "TRUE",
        "false",
        "False",
        "1",
        "yes",
        "on",
        "",
        " true",
        "true ",
        " true ",
        "truee",
    ])
    def test_privacy_variants_fail(self, valid_form_data, invalid_privacy_value):
        valid_form_data["privacy"] = invalid_privacy_value
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_missing_key_fails(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormMultipleErrors:
    """Tests scenarios with multiple simultaneous validation failures."""

    def test_all_fields_invalid_returns_all_errors(self):
        data = {
            "first_name": "",
            "last_name": "   ",
            "email": "notanemail",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert len(errors) == 6
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_partial_errors_first_name_and_email(self, valid_form_data):
        valid_form_data["first_name"] = ""
        valid_form_data["email"] = "invalid-email"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert len(errors) == 2
        assert "first_name" in errors
        assert "email" in errors
        assert "last_name" not in errors
        assert "subject" not in errors
        assert "message" not in errors
        assert "privacy" not in errors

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
        status, errors = validate_contact_form({"email": "notanemail", "privacy": "false"})
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestValidateContactFormFullExample:
    """Full end-to-end example test from specification."""

    def test_full_valid_example(self):
        input_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }
        status, result = validate_contact_form(input_data)
        assert status == "ok"
        assert result == input_data
        assert result is input_data


class TestValidateContactFormReturnType:
    """Tests verifying the shape/type of the returned tuple."""

    def test_returns_tuple(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_ok_status_is_string(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert isinstance(status, str)
        assert status == "ok"

    def test_error_status_is_string(self):
        status, _ = validate_contact_form({})
        assert isinstance(status, str)
        assert status == "error"

    def test_error_map_is_dict_of_strings(self):
        _, errors = validate_contact_form({})
        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)

    def test_ok_result_is_dict(self, valid_form_data):
        _, result = validate_contact_form(valid_form_data)
        assert isinstance(result, dict)


class TestValidateContactFormUnknownFields:
    """Tests to ensure unknown fields don't interfere with validation."""

    def test_unknown_field_does_not_cause_error(self, valid_form_data):
        valid_form_data["phone_number"] = "12345"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_unknown_field_preserved_in_output(self, valid_form_data):
        valid_form_data["extra_field"] = "extra_value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["extra_field"] == "extra_value"

    def test_unknown_fields_do_not_appear_in_errors(self):
        data = {"unknown_field": "some_value"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "unknown_field" not in errors


class TestValidateContactFormEdgeCases:
    """Additional edge case tests."""

    def test_none_value_for_field_treated_as_blank(self):
        """If a field value is None, it should be treated as blank/missing."""
        data = {
            "first_name": None,
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_privacy_none_value_fails(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": None
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_single_character_values_pass(self):
"""Comprehensive pytest test suite for validate_contact_form."""
import pytest

from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """Returns a fully valid contact form dictionary."""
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

    def test_valid_form_returns_ok_and_same_data(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_returns_exact_same_object(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_unknown_extra_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"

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

    @pytest.mark.parametrize(
        "email",
        [
            "a@b.co",
            "john.doe@example.com",
            "john+tag@example.co.uk",
            "j@e.io",
            "user_name@sub.domain.com",
        ],
    )
    def test_valid_form_various_valid_emails(self, valid_form_data, email):
        valid_form_data["email"] = email

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result["email"] == email


class TestMissingRequiredFields:
    """Tests for missing or blank required fields."""

    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_first_name_key(self, valid_form_data):
        del valid_form_data["first_name"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_blank_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_missing_last_name(self, valid_form_data):
        del valid_form_data["last_name"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_blank_last_name(self, valid_form_data):
        valid_form_data["last_name"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_subject(self, valid_form_data):
        del valid_form_data["subject"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_blank_subject(self, valid_form_data):
        valid_form_data["subject"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "    "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message(self, valid_form_data):
        del valid_form_data["message"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_blank_message(self, valid_form_data):
        valid_form_data["message"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "  \t  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_missing_email_key(self, valid_form_data):
        del valid_form_data["email"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_blank_email(self, valid_form_data):
        valid_form_data["email"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_whitespace_only_email_treated_as_blank_not_invalid_format(
        self, valid_form_data
    ):
        valid_form_data["email"] = "   "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"


class TestEmailFormatValidation:
    """Tests for email format validation errors."""

    @pytest.mark.parametrize(
        "invalid_email",
        [
            "notanemail",
            "missing-at-sign.com",
            "@missing-local-part.com",
            "missing-domain@",
            "double@@at.com",
            "no-dot@domain",
            "spaces in@email.com",
            "trailing-space@email.com ",
            "user@domain@domain.com",
        ],
    )
    def test_invalid_email_formats(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_with_only_whitespace_gives_blank_error_not_format_error(
        self, valid_form_data
    ):
        valid_form_data["email"] = "     "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["email"] != "Bitte gib eine gültige E-Mail-Adresse ein"


class TestPrivacyValidation:
    """Tests for privacy field validation."""

    def test_missing_privacy_key(self, valid_form_data):
        del valid_form_data["privacy"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    @pytest.mark.parametrize(
        "privacy_value",
        ["false", "True", "TRUE", "1", "yes", "on", "", " true", "true ", "0"],
    )
    def test_privacy_variants_that_are_invalid(self, valid_form_data, privacy_value):
        valid_form_data["privacy"] = privacy_value

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_string_is_valid(self, valid_form_data):
        valid_form_data["privacy"] = "true"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data


class TestMultipleFieldErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_all_fields_blank_returns_all_errors(self):
        data = {
            "first_name": "",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": "",
        }

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert len(errors) == 6
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_invalid_email_and_privacy_together(self):
        data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Frage",
            "privacy": "false",
        }

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_partial_missing_fields_reports_only_those_errors(self):
        data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Betreff",
            "message": "Nachricht",
            "privacy": "true",
        }

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}


class TestNonStringFieldTypes:
    """Tests for defensive handling of unexpected non-string values."""

    def test_none_value_for_required_field_treated_as_invalid(self, valid_form_data):
        valid_form_data["first_name"] = None

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_integer_value_for_required_field_treated_as_invalid(
        self, valid_form_data
    ):
        valid_form_data["message"] = 12345

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_none_value_for_email_treated_as_blank(self, valid_form_data):
        valid_form_data["email"] = None

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_non_string_privacy_value_invalid(self, valid_form_data):
        valid_form_data["privacy"] = True

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_none_privacy_value_invalid(self, valid_form_data):
        valid_form_data["privacy"] = None

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestUnknownFieldsIgnored:
    """Tests ensuring unexpected keys do not affect validation outcome."""

    def test_unknown_field_does_not_cause_error(self, valid_form_data):
        valid_form_data["phone_number"] = "12345"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result["phone_number"] == "12345"

    def test_unknown_field_alone_with_missing_required_fields(self):
        data = {"unexpected_field": "value"}

        status, errors = validate_contact_form(data)

        assert status == "error"
        assert "unexpected_field" not in errors
        assert len(errors) == 6


class TestReturnTypeStructure:
    """Tests verifying the shape and types of returned values."""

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

    def test_error_status_is_error_string(self):
        status, _ = validate_contact_form({})

        assert status == "error"

    def test_error_map_is_dict_with_string_keys_and_values(self):
        _, errors = validate_contact_form({})

        assert isinstance(errors, dict)
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)
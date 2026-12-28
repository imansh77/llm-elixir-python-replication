"""Comprehensive pytest test cases for validate_contact_form."""

import pytest
from implementation import validate_contact_form


VALID_FORM = {
    "first_name": "Anna",
    "last_name": "Muster",
    "email": "anna@example.com",
    "subject": "Kontakt",
    "message": "Ich habe eine Frage.",
    "privacy": "true",
}


@pytest.fixture
def valid_form():
    """Return a fresh copy of a fully valid contact form."""
    return dict(VALID_FORM)


class TestValidContactForm:
    """Tests for successful validation cases."""

    def test_valid_form_returns_ok_and_same_data(self, valid_form):
        status, result = validate_contact_form(valid_form)
        assert status == "ok"
        assert result == valid_form

    def test_valid_form_returns_exact_same_object(self, valid_form):
        status, result = validate_contact_form(valid_form)
        assert status == "ok"
        assert result is valid_form

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form):
        valid_form["extra_field"] = "should be ignored"
        status, result = validate_contact_form(valid_form)
        assert status == "ok"
        assert result == valid_form

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self, valid_form):
        valid_form["first_name"] = "  Anna  "
        valid_form["message"] = "  Hallo!  "
        status, result = validate_contact_form(valid_form)
        assert status == "ok"
        assert result == valid_form

    @pytest.mark.parametrize(
        "email",
        [
            "john@example.com",
            "john.doe@example.co.uk",
            "j@d.io",
            "user+tag@example.com",
        ],
    )
    def test_valid_email_formats(self, valid_form, email):
        valid_form["email"] = email
        status, result = validate_contact_form(valid_form)
        assert status == "ok"


class TestMissingRequiredFields:
    """Tests for missing / blank required fields."""

    @pytest.mark.parametrize(
        "field,expected_message",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ],
    )
    def test_missing_field_key_produces_error(self, valid_form, field, expected_message):
        del valid_form[field]
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors[field] == expected_message

    @pytest.mark.parametrize(
        "field,expected_message",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ],
    )
    def test_empty_string_field_produces_error(self, valid_form, field, expected_message):
        valid_form[field] = ""
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors[field] == expected_message

    @pytest.mark.parametrize(
        "field,expected_message",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ],
    )
    def test_whitespace_only_field_produces_error(self, valid_form, field, expected_message):
        valid_form[field] = "   "
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors[field] == expected_message

    def test_whitespace_only_including_tabs_and_newlines(self, valid_form):
        valid_form["first_name"] = "\t\n  \t"
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"


class TestEmailValidation:
    """Tests specifically for email formatting rules."""

    @pytest.mark.parametrize(
        "invalid_email",
        [
            "notanemail",
            "missing_at_sign.com",
            "missing_domain@",
            "@missing_local.com",
            "no_dot@example",
            "spaces in@email.com",
            "double@@example.com",
        ],
    )
    def test_invalid_email_format_produces_error(self, valid_form, invalid_email):
        valid_form["email"] = invalid_email
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_empty_email_shows_blank_error_not_format_error(self, valid_form):
        valid_form["email"] = ""
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_whitespace_only_email_shows_blank_error(self, valid_form):
        valid_form["email"] = "   "
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_email_with_surrounding_whitespace_is_trimmed_before_validation(self, valid_form):
        valid_form["email"] = "  anna@example.com  "
        status, result = validate_contact_form(valid_form)
        assert status == "ok"


class TestPrivacyValidation:
    """Tests for the privacy agreement field."""

    def test_privacy_missing_produces_error(self, valid_form):
        del valid_form["privacy"]
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    @pytest.mark.parametrize(
        "privacy_value",
        ["false", "True", "TRUE", "1", "yes", "", " true", "true ", "truex"],
    )
    def test_privacy_invalid_variants_produce_error(self, valid_form, privacy_value):
        valid_form["privacy"] = privacy_value
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_string_passes(self, valid_form):
        valid_form["privacy"] = "true"
        status, result = validate_contact_form(valid_form)
        assert status == "ok"


class TestMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_all_fields_missing_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_partial_errors_first_name_and_privacy(self):
        form = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_invalid_email_and_privacy_false(self):
        form = {"email": "notanemail", "privacy": "false"}
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "subject" in errors
        assert "message" in errors

    def test_valid_form_but_missing_privacy_only_error(self, valid_form):
        del valid_form["privacy"]
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestNonStringValues:
    """Tests for unexpected non-string values in fields."""

    def test_non_string_field_value_treated_as_invalid(self, valid_form):
        valid_form["first_name"] = 123
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"

    def test_none_field_value_treated_as_invalid(self, valid_form):
        valid_form["message"] = None
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_non_string_privacy_value_fails(self, valid_form):
        valid_form["privacy"] = True
        status, errors = validate_contact_form(valid_form)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestEmptyInput:
    """Tests for completely empty or minimal inputs."""

    def test_empty_dict_returns_error(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert len(errors) == 6

    def test_error_map_keys_are_strings(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert all(isinstance(key, str) for key in errors)
        assert all(isinstance(value, str) for value in errors.values())
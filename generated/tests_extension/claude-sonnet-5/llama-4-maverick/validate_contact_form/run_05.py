"""
Comprehensive pytest test suite for validate_contact_form implementation.
"""
import pytest
from implementation import validate_contact_form


VALID_FORM = {
    "first_name": "Anna",
    "last_name": "Muster",
    "email": "anna@example.com",
    "subject": "Kontakt",
    "message": "Ich habe eine Frage.",
    "privacy": "true"
}

ERROR_MESSAGES = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib eine gültige E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
    "privacy": "Bitte bestätige die Datenschutzrichtlinie"
}


@pytest.fixture
def valid_form_data():
    """Returns a fresh copy of valid form data for each test."""
    return dict(VALID_FORM)


class TestValidContactFormSuccess:
    """Tests for successful validation scenarios."""

    def test_valid_form_returns_ok_status(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_form_returns_same_input_data(self, valid_form_data):
        _, result = validate_contact_form(valid_form_data)
        assert result == valid_form_data

    def test_valid_form_returns_unmodified_dict_identity_content(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_extra_unknown_fields_is_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
        form = {
            "first_name": "  Anna  ",
            "last_name": "  Muster  ",
            "email": "anna@example.com",
            "subject": "  Kontakt  ",
            "message": "  Ich habe eine Frage.  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(form)
        assert status == "ok"
        assert result == form


class TestValidContactFormMissingFields:
    """Tests for missing required fields."""

    def test_completely_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})
        assert status == "error"
        assert errors == ERROR_MESSAGES

    def test_missing_first_name_only(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": ERROR_MESSAGES["first_name"]}

    def test_missing_last_name_only(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"last_name": ERROR_MESSAGES["last_name"]}

    def test_missing_email_only(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_missing_subject_only(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"subject": ERROR_MESSAGES["subject"]}

    def test_missing_message_only(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"message": ERROR_MESSAGES["message"]}

    def test_missing_privacy_only(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": ERROR_MESSAGES["privacy"]}

    def test_missing_multiple_fields(self):
        form = {"privacy": "true"}
        status, errors = validate_contact_form(form)
        assert status == "error"
        expected = {
            "first_name": ERROR_MESSAGES["first_name"],
            "last_name": ERROR_MESSAGES["last_name"],
            "email": ERROR_MESSAGES["email"],
            "subject": ERROR_MESSAGES["subject"],
            "message": ERROR_MESSAGES["message"],
        }
        assert errors == expected


class TestValidContactFormBlankFields:
    """Tests for blank/whitespace-only fields."""

    def test_empty_string_first_name(self, valid_form_data):
        valid_form_data["first_name"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": ERROR_MESSAGES["first_name"]}

    def test_whitespace_only_first_name(self, valid_form_data):
        valid_form_data["first_name"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"first_name": ERROR_MESSAGES["first_name"]}

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"last_name": ERROR_MESSAGES["last_name"]}

    def test_empty_string_email(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_whitespace_only_email_shows_blank_error_not_format_error(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}
        # Only one error for email, not duplicated
        assert list(errors.keys()).count("email") == 1

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"subject": ERROR_MESSAGES["subject"]}

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"message": ERROR_MESSAGES["message"]}

    def test_all_fields_blank(self):
        form = {
            "first_name": "",
            "last_name": "   ",
            "email": "",
            "subject": "\t",
            "message": "\n",
            "privacy": ""
        }
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert errors == ERROR_MESSAGES


class TestValidContactFormEmailValidation:
    """Tests for email format validation."""

    def test_invalid_email_no_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_invalid_email_no_domain(self, valid_form_data):
        valid_form_data["email"] = "user@"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_invalid_email_no_tld(self, valid_form_data):
        valid_form_data["email"] = "user@example"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_invalid_email_no_username(self, valid_form_data):
        valid_form_data["email"] = "@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "user name@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "user@@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_invalid_email_double_at_split(self, valid_form_data):
        valid_form_data["email"] = "user@ex@ample.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": ERROR_MESSAGES["email"]}

    def test_valid_email_with_subdomain(self, valid_form_data):
        valid_form_data["email"] = "user@mail.example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_plus_sign(self, valid_form_data):
        valid_form_data["email"] = "user+tag@example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_dots_in_username(self, valid_form_data):
        valid_form_data["email"] = "first.last@example.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_valid_email_with_numbers(self, valid_form_data):
        valid_form_data["email"] = "user123@example123.com"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_email_with_leading_trailing_whitespace_valid(self, valid_form_data):
        valid_form_data["email"] = "  anna@example.com  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidContactFormPrivacyValidation:
    """Tests for privacy field validation."""

    def test_privacy_false_string(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": ERROR_MESSAGES["privacy"]}

    def test_privacy_capital_true(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": ERROR_MESSAGES["privacy"]}

    def test_privacy_all_caps_true(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": ERROR_MESSAGES["privacy"]}

    def test_privacy_boolean_like_1(self, valid_form_data):
        valid_form_data["privacy"] = "1"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": ERROR_MESSAGES["privacy"]}

    def test_privacy_with_whitespace_around_true(self, valid_form_data):
        valid_form_data["privacy"] = " true "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": ERROR_MESSAGES["privacy"]}

    def test_privacy_empty_string(self, valid_form_data):
        valid_form_data["privacy"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": ERROR_MESSAGES["privacy"]}

    def test_privacy_exact_true_string_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidContactFormMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_multiple_blank_fields_all_reported(self):
        form = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Hallo",
            "privacy": "false"
        }
        status, errors = validate_contact_form(form)
        assert status == "error"
        expected = {
            "first_name": ERROR_MESSAGES["first_name"],
            "last_name": ERROR_MESSAGES["last_name"],
            "email": ERROR_MESSAGES["email"],
            "privacy": ERROR_MESSAGES["privacy"]
        }
        assert errors == expected

    def test_example_from_spec_first_name_blank(self):
        status, errors = validate_contact_form({"first_name": "", "privacy": "true"})
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "privacy" not in errors  # privacy is "true", so should pass

    def test_example_from_spec_invalid_email_and_privacy(self):
        status, errors = validate_contact_form({"email": "notanemail", "privacy": "false"})
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert "first_name" in errors
        assert "last_name" in errors
        assert "subject" in errors
        assert "message" in errors

    def test_all_fields_invalid_returns_all_error_keys(self):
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
        assert set(errors.keys()) == set(ERROR_MESSAGES.keys())


class TestValidContactFormUnknownFields:
    """Tests ensuring unknown/extra fields don't affect validation."""

    def test_unknown_field_does_not_cause_error(self, valid_form_data):
        valid_form_data["unexpected_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert "unexpected_field" not in result or result["unexpected_field"] == "some value"

    def test_unknown_field_not_present_in_error_map(self):
        form = {"unexpected_field": "value", "privacy": "true"}
        status, errors = validate_contact_form(form)
        assert status == "error"
        assert "unexpected_field" not in errors

    def test_multiple_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["foo"] = "bar"
        valid_form_data["baz"] = "qux"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidContactFormReturnTypes:
    """Tests to verify the correct return type structure."""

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

    def test_error_map_is_dict(self):
        _, errors = validate_contact_form({})
        assert is
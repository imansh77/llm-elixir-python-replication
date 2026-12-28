"""
Comprehensive pytest test suite for validate_contact_form.

The implementation under test is expected to live in `implementation.py`
in the same directory as this test file.
"""

import pytest

from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    """Return a fully valid contact form dict."""
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
        "privacy": "true",
    }


class TestValidContactForm:
    """Tests for the happy path where input is valid."""

    def test_valid_form_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_returns_same_dict_object(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_unknown_extra_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "should be ignored"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_surrounding_whitespace_in_values(self, valid_form_data):
        valid_form_data["first_name"] = "  Anna  "
        valid_form_data["last_name"] = "  Muster  "

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    @pytest.mark.parametrize(
        "email",
        [
            "a@b.co",
            "john.doe@example.com",
            "john+doe@example.co.uk",
            "user_name@sub.domain.com",
            "123@456.com",
        ],
    )
    def test_valid_email_formats(self, valid_form_data, email):
        valid_form_data["email"] = email

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data


class TestMissingRequiredFields:
    """Tests for cases where required fields are missing entirely."""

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


class TestBlankRequiredFields:
    """Tests for cases where required fields are present but blank/whitespace."""

    def test_empty_string_first_name(self, valid_form_data):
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
        valid_form_data["last_name"] = "\t\n  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "    "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "\n\n"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_whitespace_only_email_shows_blank_error_not_format_error(
        self, valid_form_data
    ):
        valid_form_data["email"] = "   "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestEmailValidation:
    """Tests specifically targeting the email format validation."""

    @pytest.mark.parametrize(
        "invalid_email",
        [
            "notanemail",
            "missing-at-sign.com",
            "missing-domain@",
            "@missing-local.com",
            "no-dot@example",
            "spaces in@email.com",
            "trailing@dot.",
            "double@@example.com",
        ],
    )
    def test_invalid_email_formats_return_error(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_only_whitespace_treated_as_blank(self, valid_form_data):
        valid_form_data["email"] = "  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_key_treated_as_blank(self, valid_form_data):
        del valid_form_data["email"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_with_leading_trailing_whitespace_is_valid_if_trimmed_ok(
        self, valid_form_data
    ):
        valid_form_data["email"] = "  anna@example.com  "

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data


class TestPrivacyValidation:
    """Tests specifically targeting the privacy agreement field."""

    @pytest.mark.parametrize(
        "invalid_privacy_value",
        ["false", "True", "TRUE", "1", "yes", "", " ", "true ", " true", "truee"],
    )
    def test_invalid_privacy_values_return_error(
        self, valid_form_data, invalid_privacy_value
    ):
        valid_form_data["privacy"] = invalid_privacy_value

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_string_is_valid(self, valid_form_data):
        valid_form_data["privacy"] = "true"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_missing_privacy_key_returns_error(self, valid_form_data):
        del valid_form_data["privacy"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestMultipleErrors:
    """Tests to ensure multiple simultaneous validation errors are reported."""

    def test_multiple_missing_fields_all_reported(self):
        form_data = {"first_name": "", "privacy": "true"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "first_name": "Bitte gib deinen Vornamen ein",
        }
        assert "privacy" not in errors

    def test_invalid_email_and_privacy_reported_together(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Test",
            "message": "Hello",
            "privacy": "false",
        }

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }

    def test_all_fields_invalid_returns_all_errors(self):
        form_data = {
            "first_name": "   ",
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "   ",
            "privacy": "False",
        }

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie",
        }


class TestUnknownFieldsIgnored:
    """Tests to confirm unexpected keys don't interfere with validation."""

    def test_unknown_field_does_not_cause_error_on_valid_form(self, valid_form_data):
        valid_form_data["unexpected_field"] = "some value"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_unknown_field_does_not_appear_in_error_map(self, valid_form_data):
        valid_form_data["first_name"] = ""
        valid_form_data["random_extra"] = "ignored"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert "random_extra" not in errors
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}


class TestReturnTypesAndStructure:
    """Tests to confirm output types/structure match specification."""

    def test_success_returns_tuple_of_str_and_dict(self, valid_form_data):
        result = validate_contact_form(valid_form_data)

        assert isinstance(result, tuple)
        assert len(result) == 2
        status, data = result
        assert isinstance(status, str)
        assert isinstance(data, dict)

    def test_error_returns_tuple_of_str_and_dict(self):
        result = validate_contact_form({})

        assert isinstance(result, tuple)
        assert len(result) == 2
        status, errors = result
        assert isinstance(status, str)
        assert isinstance(errors, dict)

    def test_error_map_values_are_strings(self):
        _, errors = validate_contact_form({})

        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)

    def test_success_status_is_exactly_ok(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_error_status_is_exactly_error(self):
        status, _ = validate_contact_form({})
        assert status == "error"


class TestInputNotMutated:
    """Tests to ensure the function doesn't transform or mutate input data."""

    def test_original_dict_not_mutated_on_success(self, valid_form_data):
        original_copy = dict(valid_form_data)

        validate_contact_form(valid_form_data)

        assert valid_form_data == original_copy

    def test_original_dict_not_mutated_on_error(self):
        form_data = {"first_name": "", "privacy": "true"}
        original_copy = dict(form_data)

        validate_contact_form(form_data)

        assert form_data == original_copy

    def test_success_result_is_identical_object_not_copy(self, valid_form_data):
        _, result = validate_contact_form(valid_form_data)

        assert result is valid_form_data
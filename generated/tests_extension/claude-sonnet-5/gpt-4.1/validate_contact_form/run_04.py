import pytest
from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john@example.com",
        "subject": "Frage",
        "message": "Hallo!",
        "privacy": "true"
    }


class TestValidateContactFormSuccess:
    def test_valid_form_returns_ok(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_returns_same_dict_instance(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self, valid_form_data):
        valid_form_data["first_name"] = "  John  "

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_various_valid_emails(self, valid_form_data):
        valid_emails = [
            "simple@example.com",
            "user.name@example.co.uk",
            "user+tag@example.org",
            "user_name@example-domain.com",
            "a@b.co",
        ]
        for email in valid_emails:
            valid_form_data["email"] = email
            status, result = validate_contact_form(valid_form_data)
            assert status == "ok", f"Failed for email: {email}"
            assert result["email"] == email


class TestValidateContactFormMissingFields:
    def test_empty_dict_returns_all_errors(self):
        status, errors = validate_contact_form({})

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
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


class TestValidateContactFormBlankFields:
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
        valid_form_data["last_name"] = "\t\n  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_blank_email(self, valid_form_data):
        valid_form_data["email"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_whitespace_only_email(self, valid_form_data):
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

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "  \n\t "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}


class TestValidateContactFormEmailValidation:
    def test_invalid_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "notanemail"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_domain(self, valid_form_data):
        valid_form_data["email"] = "user@"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_local_part(self, valid_form_data):
        valid_form_data["email"] = "@example.com"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_missing_tld(self, valid_form_data):
        valid_form_data["email"] = "user@example"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_with_spaces(self, valid_form_data):
        valid_form_data["email"] = "user name@example.com"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_invalid_email_multiple_at_symbols(self, valid_form_data):
        valid_form_data["email"] = "user@@example.com"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_empty_email_only_shows_blank_error_not_regex_error(self, valid_form_data):
        valid_form_data["email"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}
        assert len(errors) == 1


class TestValidateContactFormPrivacyValidation:
    def test_privacy_false_string(self, valid_form_data):
        valid_form_data["privacy"] = "false"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_all_caps_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "TRUE"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_empty_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = ""

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_whitespace_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = " true "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_numeric_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "1"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    def test_multiple_blank_fields_return_all_errors(self):
        form_data = {"first_name": "", "privacy": "true"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
        }

    def test_invalid_email_and_privacy_together(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_all_fields_invalid(self):
        form_data = {
            "first_name": "",
            "last_name": "  ",
            "email": "invalid",
            "subject": "",
            "message": "   ",
            "privacy": "no"
        }

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert len(errors) == 6
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormEdgeCases:
    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["unexpected_field"] = "some random value"
        valid_form_data["another_unknown"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result == valid_form_data

    def test_form_data_with_only_privacy_field(self):
        form_data = {"privacy": "true"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert "privacy" not in errors
        assert "first_name" in errors
        assert "last_name" in errors
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors

    def test_none_values_in_form_data_treated_as_missing(self):
        form_data = {
            "first_name": None,
            "last_name": "Doe",
            "email": "test@example.com",
            "subject": "Test",
            "message": "Test message",
            "privacy": "true"
        }

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert "first_name" in errors

    def test_email_with_valid_subdomain(self, valid_form_data):
        valid_form_data["email"] = "user@mail.example.com"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_original_input_not_mutated_on_success(self, valid_form_data):
        original_copy = dict(valid_form_data)

        validate_contact_form(valid_form_data)

        assert valid_form_data == original_copy

    def test_original_input_not_mutated_on_failure(self):
        form_data = {"first_name": "", "privacy": "false"}
        original_copy = dict(form_data)

        validate_contact_form(form_data)

        assert form_data == original_copy

    def test_error_map_only_contains_string_values(self):
        form_data = {}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        for key, value in errors.items():
            assert isinstance(key, str)
            assert isinstance(value, str)

    def test_return_type_is_tuple(self, valid_form_data):
        result = validate_contact_form(valid_form_data)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_status_is_ok_or_error_string(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status in ("ok", "error")

        invalid_data = {}
        status, _ = validate_contact_form(invalid_data)
        assert status in ("ok", "error")
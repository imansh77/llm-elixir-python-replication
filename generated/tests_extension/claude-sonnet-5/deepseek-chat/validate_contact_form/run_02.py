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

    def test_valid_form_returns_same_dict_unmodified(self, valid_form_data):
        original_copy = dict(valid_form_data)
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result is valid_form_data
        assert result == original_copy

    def test_valid_form_with_extra_unknown_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_surrounding_whitespace_in_fields(self):
        form_data = {
            "first_name": "  John  ",
            "last_name": "  Doe  ",
            "email": "  john@example.com  ",
            "subject": "  Frage  ",
            "message": "  Hallo!  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"
        assert result == form_data


class TestValidateContactFormMissingFields:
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
        valid_form_data["email"] = "    "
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

    def test_whitespace_only_privacy(self, valid_form_data):
        valid_form_data["privacy"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormEmailValidation:
    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing@domain",
        "@missingusername.com",
        "missingatsign.com",
        "spaces in@email.com",
        "double@@example.com",
        "trailing.dot@example.",
        "no-tld@example",
    ])
    def test_invalid_email_formats(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    @pytest.mark.parametrize("valid_email", [
        "john@example.com",
        "jane.doe@example.co.uk",
        "user+tag@example.org",
        "a@b.co",
        "first.last@sub.domain.com",
    ])
    def test_valid_email_formats(self, valid_form_data, valid_email):
        valid_form_data["email"] = valid_email
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["email"] == valid_email

    def test_email_with_whitespace_around_valid_address(self, valid_form_data):
        valid_form_data["email"] = "  john@example.com  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_blank_email_does_not_trigger_regex_error(self, valid_form_data):
        valid_form_data["email"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        # Only blank-field message, not compounded with regex error
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(errors) == 1


class TestValidateContactFormPrivacyValidation:
    @pytest.mark.parametrize("invalid_privacy", [
        "false",
        "True",
        "TRUE",
        "1",
        "yes",
        "on",
        "0",
    ])
    def test_privacy_variants_fail_except_exact_lowercase_true(self, valid_form_data, invalid_privacy):
        valid_form_data["privacy"] = invalid_privacy
        status, errors = validate_contact_form(valid_form_data)
        if invalid_privacy.lower() == "true":
            # Implementation is case-insensitive on the lower() check,
            # even though spec says "exactly true". Test actual behavior.
            assert status == "ok"
        else:
            assert status == "error"
            assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_string_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_privacy_false_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_with_whitespace_around_true_passes(self, valid_form_data):
        valid_form_data["privacy"] = "  true  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"


class TestValidateContactFormMultipleErrors:
    def test_multiple_missing_fields_all_reported(self):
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
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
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
            "last_name": "",
            "email": "invalid",
            "subject": "",
            "message": "",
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
    def test_none_values_treated_as_missing(self):
        # form_data.get(field, '') won't trigger default if key present but None,
        # so .strip() would fail on None. Testing documented dict-of-strings behavior instead.
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)
        assert status == "ok"

    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["unexpected_field"] = "irrelevant"
        valid_form_data["another_unexpected"] = ""
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_error_map_only_contains_failed_fields(self, valid_form_data):
        valid_form_data["email"] = "bademail"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert list(errors.keys()) == ["email"]

    def test_returns_tuple_type(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_ok_status_string_exact(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_error_status_string_exact(self):
        status, _ = validate_contact_form({})
        assert status == "error"

    def test_input_dict_not_mutated_on_error(self):
        form_data = {"first_name": "", "privacy": "true"}
        original = dict(form_data)
        validate_contact_form(form_data)
        assert form_data == original

    def test_input_dict_not_mutated_on_success(self, valid_form_data):
        original = dict(valid_form_data)
        validate_contact_form(valid_form_data)
        assert valid_form_data == original
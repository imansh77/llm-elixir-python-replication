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

    def test_valid_form_returns_same_input_object(self, valid_form_data):
        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"
        assert result is valid_form_data

    def test_valid_form_with_unknown_extra_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "something"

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

    def test_valid_email_formats(self):
        emails = [
            "test@example.com",
            "user.name@example.co.uk",
            "user+tag@example.org",
            "a@b.co"
        ]
        for email in emails:
            form_data = {
                "first_name": "John",
                "last_name": "Doe",
                "email": email,
                "subject": "Frage",
                "message": "Hallo!",
                "privacy": "true"
            }
            status, result = validate_contact_form(form_data)
            assert status == "ok", f"Expected ok for email: {email}"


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

    def test_missing_first_name(self, valid_form_data):
        del valid_form_data["first_name"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name(self, valid_form_data):
        del valid_form_data["last_name"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_email(self, valid_form_data):
        del valid_form_data["email"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_missing_subject(self, valid_form_data):
        del valid_form_data["subject"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message(self, valid_form_data):
        del valid_form_data["message"]

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_privacy(self, valid_form_data):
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
        valid_form_data["last_name"] = "\t\n"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_subject(self, valid_form_data):
        valid_form_data["subject"] = "  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self, valid_form_data):
        valid_form_data["message"] = "  "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_whitespace_only_email_treated_as_blank(self, valid_form_data):
        valid_form_data["email"] = "   "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormEmailValidation:
    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missingatsign.com",
        "missing@domain",
        "@missingusername.com",
        "spaces in@email.com",
        "double@@example.com",
        "trailingdot@example.",
        "user@.com",
    ])
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_with_only_whitespace_shows_blank_error_only(self, valid_form_data):
        valid_form_data["email"] = "   "

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormPrivacyValidation:
    @pytest.mark.parametrize("invalid_privacy", [
        "True",
        "TRUE",
        "false",
        "1",
        "yes",
        "",
        "  ",
        "true ",  # trailing space stripped, becomes "true" -- should still pass
    ])
    def test_privacy_variants(self, valid_form_data, invalid_privacy):
        valid_form_data["privacy"] = invalid_privacy

        status, result = validate_contact_form(valid_form_data)

        if invalid_privacy.strip() == "true":
            assert status == "ok"
        else:
            assert status == "error"
            assert result.get("privacy") == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_string_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_privacy_false_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormMultipleErrors:
    def test_multiple_invalid_fields_returns_all_errors(self):
        form_data = {
            "first_name": "",
            "last_name": "",
            "email": "notanemail",
            "subject": "Kontakt",
            "message": "Hallo",
            "privacy": "false"
        }

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_all_fields_missing_and_privacy_invalid(self):
        form_data = {"email": "bad_email", "privacy": "no"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_example_from_spec_missing_first_name(self):
        form_data = {"first_name": "", "privacy": "true"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_example_from_spec_invalid_email_and_privacy(self):
        form_data = {"email": "notanemail", "privacy": "false"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"


class TestValidateContactFormEdgeCases:
    def test_valid_form_from_spec_example(self):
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

    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["unexpected_field"] = "value"
        valid_form_data["another_unexpected"] = ""

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_email_missing_at_symbol(self, valid_form_data):
        valid_form_data["email"] = "johnexample.com"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_email_missing_domain_dot(self, valid_form_data):
        valid_form_data["email"] = "john@examplecom"

        status, errors = validate_contact_form(valid_form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_only_privacy_true_with_all_else_missing(self):
        form_data = {"privacy": "true"}

        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert "privacy" not in errors
        assert len(errors) == 5

    def test_first_name_with_special_characters(self, valid_form_data):
        valid_form_data["first_name"] = "Jöhn-Ännê"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_message_with_newlines_and_content(self, valid_form_data):
        valid_form_data["message"] = "Line1\nLine2\nLine3"

        status, result = validate_contact_form(valid_form_data)

        assert status == "ok"

    def test_returns_tuple_type(self, valid_form_data):
        result = validate_contact_form(valid_form_data)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_result_is_tuple_with_dict(self):
        result = validate_contact_form({})

        assert isinstance(result, tuple)
        status, errors = result
        assert isinstance(status, str)
        assert isinstance(errors, dict)

    def test_ok_result_is_tuple_with_dict(self, valid_form_data):
        result = validate_contact_form(valid_form_data)

        assert isinstance(result, tuple)
        status, data = result
        assert isinstance(status, str)
        assert isinstance(data, dict)
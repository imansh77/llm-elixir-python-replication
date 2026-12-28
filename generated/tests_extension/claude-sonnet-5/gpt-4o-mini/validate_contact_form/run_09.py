import pytest
from implementation import validate_contact_form


class TestValidateContactFormSuccess:
    def test_valid_form_returns_ok(self):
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
        assert result == form_data

    def test_valid_form_returns_same_dict_instance(self):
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
        assert result is form_data

    def test_valid_form_with_unknown_fields_ignored(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
            "unexpected_field": "some value"
        }
        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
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

    def test_valid_email_with_multiple_dots(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john.doe@sub.example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data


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

    def test_missing_first_name_only(self):
        form_data = {
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self):
        form_data = {
            "first_name": "John",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_subject_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_email_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_missing_privacy_only(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormBlankFields:
    def test_blank_first_name(self):
        form_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self):
        form_data = {
            "first_name": "   ",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self):
        form_data = {
            "first_name": "John",
            "last_name": "\t\n",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_subject(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "    ",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "   ",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_blank_email(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_whitespace_only_email(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "   ",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}


class TestValidateContactFormInvalidEmail:
    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing-at-sign.com",
        "missing-domain@",
        "@missing-local.com",
        "no-tld@domain",
        "spaces in@email.com",
        "email@with space.com",
        "double@@at.com",
        "trailing-dot@domain.",
        "@.",
    ])
    def test_invalid_email_formats(self, invalid_email):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": invalid_email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    @pytest.mark.parametrize("valid_email", [
        "john@example.com",
        "john.doe@example.com",
        "j@e.co",
        "user+tag@example.co.uk",
        "user_name@example-domain.com",
        "123@456.com",
    ])
    def test_valid_email_formats(self, valid_email):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": valid_email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data


class TestValidateContactFormPrivacy:
    @pytest.mark.parametrize("privacy_value", [
        "false",
        "True",
        "TRUE",
        "1",
        "yes",
        "",
        " true",
        "true ",
        "truee",
    ])
    def test_invalid_privacy_variants(self, privacy_value):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": privacy_value
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_string_passes(self):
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
        assert result == form_data

    def test_missing_privacy_key(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert "privacy" in errors
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormMultipleErrors:
    def test_all_fields_invalid(self):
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
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_email_and_privacy_invalid(self):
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

    def test_partial_form_from_spec_example(self):
        status, errors = validate_contact_form({"email": "notanemail", "privacy": "false"})

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_first_name_only_blank_spec_example(self):
        status, errors = validate_contact_form({"first_name": "", "privacy": "true"})

        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein"
        }


class TestValidateContactFormEdgeCases:
    def test_none_values_treated_as_missing(self):
        form_data = {
            "first_name": None,
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        with pytest.raises(AttributeError):
            validate_contact_form(form_data)

    def test_extra_unknown_keys_do_not_cause_errors(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true",
            "extra_field_1": "ignored",
            "extra_field_2": "also ignored"
        }
        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data

    def test_error_map_does_not_include_valid_fields(self):
        form_data = {
            "first_name": "John",
            "last_name": "",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        status, errors = validate_contact_form(form_data)

        assert status == "error"
        assert "first_name" not in errors
        assert "email" not in errors
        assert "subject" not in errors
        assert "message" not in errors
        assert "privacy" not in errors
        assert "last_name" in errors

    def test_long_valid_input_values(self):
        form_data = {
            "first_name": "A" * 100,
            "last_name": "B" * 100,
            "email": "long.email.address@example-domain.com",
            "subject": "S" * 200,
            "message": "M" * 1000,
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data

    def test_special_characters_in_names_are_valid(self):
        form_data = {
            "first_name": "Jöhn-Ötto",
            "last_name": "O'Brien-Müller",
            "email": "john@example.com",
            "subject": "Frage über etwas",
            "message": "Hallo! Wie geht's?",
            "privacy": "true"
        }
        status, result = validate_contact_form(form_data)

        assert status == "ok"
        assert result == form_data

    def test_return_type_is_tuple(self):
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)

        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_error_return_type_is_tuple_with_dict(self):
        result = validate_contact_form({})

        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "error"
        assert isinstance(result[1], dict)

    def test_ok_return_type_is_tuple_with_dict
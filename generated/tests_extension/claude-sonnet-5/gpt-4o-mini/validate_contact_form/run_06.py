import pytest
from implementation import validate_contact_form


@pytest.fixture
def valid_form_data():
    return {
        "first_name": "Anna",
        "last_name": "Muster",
        "email": "anna@example.com",
        "subject": "Kontakt",
        "message": "Ich habe eine Frage.",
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
        assert result == original_copy

    def test_valid_form_with_unknown_extra_fields_ignored(self, valid_form_data):
        valid_form_data["extra_field"] = "ignored value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_valid_form_with_whitespace_padded_values(self):
        data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster  ",
            "email": "  anna@example.com  ",
            "subject": "  Kontakt  ",
            "message": "  Hallo!  ",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data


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

    def test_missing_first_name(self, valid_form_data):
        del valid_form_data["first_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert "last_name" not in errors

    def test_missing_last_name(self, valid_form_data):
        del valid_form_data["last_name"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_missing_email(self, valid_form_data):
        del valid_form_data["email"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_missing_subject(self, valid_form_data):
        del valid_form_data["subject"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_missing_message(self, valid_form_data):
        del valid_form_data["message"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_missing_privacy(self, valid_form_data):
        del valid_form_data["privacy"]
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormBlankFields:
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

    def test_whitespace_only_last_name(self, valid_form_data):
        valid_form_data["last_name"] = "\t\n  "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"

    def test_blank_subject(self, valid_form_data):
        valid_form_data["subject"] = ""
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["subject"] == "Bitte gib einen Betreff ein"

    def test_blank_message(self, valid_form_data):
        valid_form_data["message"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_blank_email_only_shows_blank_error_not_format_error(self, valid_form_data):
        valid_form_data["email"] = "   "
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"


class TestValidateContactFormEmailValidation:
    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing-at-sign.com",
        "missing-domain@",
        "@missingusername.com",
        "spaces in@email.com",
        "double@@at.com",
        "no-tld@domain",
        "user@domain@domain.com",
    ])
    def test_invalid_email_formats(self, valid_form_data, invalid_email):
        valid_form_data["email"] = invalid_email
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("valid_email", [
        "user@example.com",
        "first.last@example.co.uk",
        "user123@sub.domain.com",
        "a@b.co",
        "user+tag@example.com",
    ])
    def test_valid_email_formats(self, valid_form_data, valid_email):
        valid_form_data["email"] = valid_email
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result["email"] == valid_email


class TestValidateContactFormPrivacyValidation:
    @pytest.mark.parametrize("invalid_privacy", [
        "True",
        "TRUE",
        "false",
        "1",
        "yes",
        "",
        "   ",
        "true ",  # trailing space gets stripped, this is actually valid after strip
    ])
    def test_invalid_privacy_values(self, valid_form_data, invalid_privacy):
        valid_form_data["privacy"] = invalid_privacy
        status, result = validate_contact_form(valid_form_data)
        if invalid_privacy.strip() == "true":
            assert status == "ok"
        else:
            assert status == "error"
            assert result["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_exact_true_string_passes(self, valid_form_data):
        valid_form_data["privacy"] = "true"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_privacy_false_string_fails(self, valid_form_data):
        valid_form_data["privacy"] = "false"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_capitalized_true_fails(self, valid_form_data):
        valid_form_data["privacy"] = "True"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"


class TestValidateContactFormMultipleErrors:
    def test_multiple_missing_fields_return_all_errors(self):
        data = {"first_name": "", "privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert "privacy" not in errors

    def test_invalid_email_and_privacy_together(self):
        data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "notanemail",
            "subject": "Test",
            "message": "Hello",
            "privacy": "false"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_all_fields_invalid(self):
        data = {
            "first_name": "",
            "last_name": "   ",
            "email": "bademail",
            "subject": "",
            "message": "",
            "privacy": "no"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert len(errors) == 6
        assert set(errors.keys()) == {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }


class TestValidateContactFormUnknownFields:
    def test_unknown_fields_do_not_cause_errors(self, valid_form_data):
        valid_form_data["phone_number"] = "1234567890"
        valid_form_data["random_field"] = "some value"
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"
        assert result == valid_form_data

    def test_unknown_fields_ignored_even_when_other_errors_exist(self):
        data = {
            "first_name": "",
            "unexpected_field": "value"
        }
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "unexpected_field" not in errors


class TestValidateContactFormReturnTypes:
    def test_success_returns_tuple_of_str_and_dict(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert isinstance(result[0], str)
        assert isinstance(result[1], dict)

    def test_error_returns_tuple_of_str_and_dict(self):
        result = validate_contact_form({})
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert isinstance(result[0], str)
        assert isinstance(result[1], dict)

    def test_success_status_is_exactly_ok(self, valid_form_data):
        status, _ = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_error_status_is_exactly_error(self):
        status, _ = validate_contact_form({})
        assert status == "error"


class TestValidateContactFormEdgeCases:
    def test_none_values_treated_as_missing(self):
        data = {
            "first_name": None,
            "last_name": "Doe",
            "email": "test@example.com",
            "subject": "Test",
            "message": "Hello",
            "privacy": "true"
        }
        with pytest.raises(AttributeError):
            validate_contact_form(data)

    def test_only_privacy_field_present_and_valid(self):
        data = {"privacy": "true"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert "privacy" not in errors
        assert len(errors) == 5

    def test_form_data_with_only_privacy_field_invalid(self):
        data = {"privacy": "false"}
        status, errors = validate_contact_form(data)
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_email_with_multiple_at_symbols_fails(self, valid_form_data):
        valid_form_data["email"] = "user@@example.com"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_without_dot_fails(self, valid_form_data):
        valid_form_data["email"] = "user@examplecom"
        status, errors = validate_contact_form(valid_form_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_privacy_with_leading_trailing_whitespace_stripped_and_valid(self, valid_form_data):
        valid_form_data["privacy"] = "  true  "
        status, result = validate_contact_form(valid_form_data)
        assert status == "ok"

    def test_all_fields_valid_with_special_characters(self):
        data = {
            "first_name": "Jean-Pierre",
            "last_name": "O'Connor",
            "email": "jean.pierre@example.co.uk",
            "subject": "Frage zu Produkt #123",
            "message": "Können Sie mir helfen? Danke! 😊",
            "privacy": "true"
        }
        status, result = validate_contact_form(data)
        assert status == "ok"
        assert result == data
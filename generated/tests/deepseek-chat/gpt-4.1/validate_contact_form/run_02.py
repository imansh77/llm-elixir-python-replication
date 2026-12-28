import pytest
from implementation import validate_contact_form

VALID_TEST_DATA = {
    "first_name": "Anna",
    "last_name": "Muster",
    "email": "anna@example.com",
    "subject": "Kontakt",
    "message": "Ich habe eine Frage.",
    "privacy": "true"
}

@pytest.fixture
def valid_form_data():
    return VALID_TEST_DATA.copy()

class TestHappyPath:
    def test_valid_form_returns_ok_status_and_input(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert result == ("ok", valid_form_data)

    def test_form_with_extra_fields_ignores_them(self, valid_form_data):
        data_with_extra = valid_form_data.copy()
        data_with_extra["extra"] = "field"
        result = validate_contact_form(data_with_extra)
        assert result == ("ok", data_with_extra)

class TestRequiredFields:
    @pytest.mark.parametrize("field", [
        "first_name", "last_name", "email", "subject", "message", "privacy"
    ])
    def test_missing_field_returns_error(self, valid_form_data, field):
        invalid_data = valid_form_data.copy()
        invalid_data.pop(field)
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert field in errors

    @pytest.mark.parametrize("field", [
        "first_name", "last_name", "email", "subject", "message"
    ])
    def test_blank_field_returns_error(self, valid_form_data, field):
        invalid_data = valid_form_data.copy()
        invalid_data[field] = ""
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert field in errors

    @pytest.mark.parametrize("field", [
        "first_name", "last_name", "email", "subject", "message"
    ])
    def test_whitespace_only_field_returns_error(self, valid_form_data, field):
        invalid_data = valid_form_data.copy()
        invalid_data[field] = "   "
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert field in errors

class TestPrivacyField:
    def test_invalid_privacy_value_returns_error(self, valid_form_data):
        invalid_data = valid_form_data.copy()
        invalid_data["privacy"] = "false"
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert "privacy" in errors
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_case_sensitive_privacy_value(self, valid_form_data):
        invalid_data = valid_form_data.copy()
        invalid_data["privacy"] = "True"
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert "privacy" in errors

class TestEmailValidation:
    def test_empty_email_shows_blank_error(self, valid_form_data):
        invalid_data = valid_form_data.copy()
        invalid_data["email"] = ""
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    @pytest.mark.parametrize("invalid_email", [
        "plainaddress",
        "@missingusername.com",
        "username@.com",
        ".username@domain.com",
        "username@domain..com",
        "username@domain.com.",
        "username@domain.c",
    ])
    def test_invalid_email_patterns(self, valid_form_data, invalid_email):
        invalid_data = valid_form_data.copy()
        invalid_data["email"] = invalid_email
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize("valid_email", [
        "simple@example.com",
        "very.common@example.com",
        "disposable.style.email.with+symbol@example.com",
        "other.email-with-hyphen@example.com",
        "fully-qualified-domain@example.com",
        "user.name+tag+sorting@example.com",
        "x@example.com",
        "example-indeed@strange-example.com",
        "admin@mailserver1",
        "example@s.example",
        "mailhost!username@example.org",
        "user%example.com@example.org",
    ])
    def test_valid_email_patterns(self, valid_form_data, valid_email):
        valid_data = valid_form_data.copy()
        valid_data["email"] = valid_email
        result = validate_contact_form(valid_data)
        assert result == ("ok", valid_data)

class TestMultipleErrors:
    def test_all_fields_invalid(self):
        invalid_data = {
            "first_name": "",
            "last_name": "",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": "false"
        }
        status, errors = validate_contact_form(invalid_data)
        assert status == "error"
        assert len(errors) == 6
        assert "first_name" in errors
        assert "last_name" in errors
        assert "email" in errors
        assert "subject" in errors
        assert "message" in errors
        assert "privacy" in errors
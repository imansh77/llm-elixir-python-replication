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


class TestValidateContactFormHappyPath:
    def test_valid_form_returns_ok_with_input(self, valid_form_data):
        result = validate_contact_form(valid_form_data)
        assert result == ("ok", valid_form_data)

    def test_extra_fields_are_ignored(self, valid_form_data):
        form_with_extra = {**valid_form_data, "extra": "data"}
        result = validate_contact_form(form_with_extra)
        assert result == ("ok", form_with_extra)


class TestValidateContactFormBlankFields:
    def test_all_fields_blank(self):
        form_data = {
            "first_name": "",
            "last_name": "    ",
            "email": "",
            "subject": "",
            "message": "",
            "privacy": ""
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_partial_blank_fields(self):
        form_data = {
            "first_name": "Valid",
            "last_name": "",
            "email": "test@example.com",
            "subject": "  ",
            "message": "Real message",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1] == {
            "last_name": "Bitte gib deinen Nachnamen ein",
            "subject": "Bitte gib einen Betreff ein"
        }


class TestValidateContactFormMissingFields:
    def test_missing_all_fields(self):
        result = validate_contact_form({})
        assert result[0] == "error"
        assert set(result[1].keys()) == {
            "first_name", "last_name", "email", "subject", "message", "privacy"
        }

    def test_missing_some_fields(self):
        form_data = {
            "first_name": "Present",
            "email": "test@example.com",
            "privacy": "true"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert set(result[1].keys()) == {"last_name", "subject", "message"}


class TestEmailValidation:
    @pytest.mark.parametrize("email", [
        "invalid",
        "missing@dot",
        "@missinglocal.com",
        "invalid@.com",
        "spaces @ example.com"
    ])
    def test_invalid_emails(self, valid_form_data, email):
        form_data = {**valid_form_data, "email": email}
        result = validate_contact_form(form_data)
        assert result == ("error", {"email": "Bitte gib eine gültige E-Mail-Adresse ein"})

    @pytest.mark.parametrize("email", [
        "valid@example.com",
        "valid.email+alias@example.co.uk",
        "valid_email@sub.example.com"
    ])
    def test_valid_emails(self, valid_form_data, email):
        form_data = {**valid_form_data, "email": email}
        result = validate_contact_form(form_data)
        assert result == ("ok", form_data)


class TestPrivacyValidation:
    def test_privacy_not_true(self, valid_form_data):
        form_data = {**valid_form_data, "privacy": "false"}
        result = validate_contact_form(form_data)
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_privacy_case_sensitive(self, valid_form_data):
        form_data = {**valid_form_data, "privacy": "True"}
        result = validate_contact_form(form_data)
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})

    def test_privacy_missing(self, valid_form_data):
        form_data = valid_form_data.copy()
        del form_data["privacy"]
        result = validate_contact_form(form_data)
        assert result == ("error", {"privacy": "Bitte bestätige die Datenschutzrichtlinie"})


class TestCombinedErrors:
    def test_multiple_errors(self):
        form_data = {
            "first_name": "",
            "email": "invalid",
            "privacy": "false"
        }
        result = validate_contact_form(form_data)
        assert result[0] == "error"
        assert result[1] == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }
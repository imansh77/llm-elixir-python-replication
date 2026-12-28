# test_validate_contact_form.py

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

class TestValidateContactForm:
    def test_valid_input_returns_ok_and_original_data(self, valid_form_data):
        # Act
        result = validate_contact_form(valid_form_data)
        # Assert
        assert result == ("ok", valid_form_data)

    @pytest.mark.parametrize(
        "missing_field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("privacy", "Bitte bestätige die Datenschutzrichtlinie"),
        ]
    )
    def test_missing_fields_return_error(self, valid_form_data, missing_field, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data.pop(missing_field)
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert missing_field in errors
        assert errors[missing_field] == expected_error

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "\t", "Bitte gib deinen Nachnamen ein"),
            ("subject", "\n", "Bitte gib einen Betreff ein"),
            ("message", " ", "Bitte gib eine Nachricht ein"),
            ("email", "   ", "Bitte gib deine E-Mail-Adresse ein"),
        ]
    )
    def test_blank_fields_return_error(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data[field] = blank_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert field in errors
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "invalid_email",
        [
            "notanemail",
            "foo@bar",
            "foo@bar.",
            "foo@.com",
            "foo@bar,com",
            "foo bar@baz.com",
            "foo@baz@bar.com",
            "@baz.com",
            "foo@bazcom",
            "foo@baz.c",
            "foo@baz..com",
            "foo@baz .com",
        ]
    )
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = invalid_email
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert "email" in errors
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "",
            "True",
            "TRUE",
            "false",
            "False",
            "1",
            "yes",
            "on",
            "0",
            "tru",
            " true",
            "true ",
            "True ",
            "tRuE",
        ]
    )
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        data = valid_form_data.copy()
        data["privacy"] = privacy_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert "privacy" in errors
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["first_name"] = ""
        data["email"] = "notanemail"
        data["privacy"] = "false"
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 3

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "   "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["foo"] = "bar"
        data["another"] = "field"
        # Act
        result = validate_contact_form(data)
        # Assert
        assert result == ("ok", data)

    def test_returns_unmodified_input_on_success(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        # Act
        status, returned_data = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert returned_data is data or returned_data == data

    def test_all_fields_missing(self):
        # Arrange
        data = {}
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib deine E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_whitespace_in_fields_is_trimmed(self, valid_form_data):
        # Arrange
        data = {
            "first_name": " Anna ",
            "last_name": "\tMuster\n",
            "email": " anna@example.com ",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true"
        }
        # Act
        status, returned_data = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert returned_data == data

    def test_email_with_leading_trailing_spaces_fails_regex(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = " anna@example.com "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
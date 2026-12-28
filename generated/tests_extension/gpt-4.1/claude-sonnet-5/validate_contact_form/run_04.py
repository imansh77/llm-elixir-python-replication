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
    def test_valid_data_returns_ok_and_input(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    @pytest.mark.parametrize(
        "field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_missing_required_fields(self, valid_form_data, field, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data.pop(field)
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_required_fields(self, valid_form_data, field, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data[field] = ""
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib deine E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_whitespace_only_required_fields(self, valid_form_data, field, expected_error):
        # Arrange
        data = valid_form_data.copy()
        data[field] = "   "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "email_value",
        [
            "notanemail",
            "foo@bar",
            "foo@bar.",
            "foo@.com",
            "foo@bar,com",
            "foo bar@baz.com",
            "foo@bar@baz.com",
            "foo@bar..com",
            "foo@bar.c",
            "@bar.com",
            "foo@.com",
            "foo@bar .com",
            "foo@bar.com ",
            " foo@bar.com",
        ]
    )
    def test_invalid_email_format(self, valid_form_data, email_value):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = email_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_only_shows_blank_error(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = ""
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert "Bitte gib eine gültige E-Mail-Adresse ein" not in errors.values()

    def test_email_whitespace_only_shows_blank_error(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "   "
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert "Bitte gib eine gültige E-Mail-Adresse ein" not in errors.values()

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "",
            "false",
            "False",
            "TRUE",
            "True",
            "yes",
            "1",
            "0",
            "tru",
            "TRUE ",
            " true",
            None,
        ]
    )
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        data = valid_form_data.copy()
        if privacy_value is None:
            data.pop("privacy")
        else:
            data["privacy"] = privacy_value
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_privacy_must_be_exactly_true(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["privacy"] = "true"
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert errors == data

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
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Email is not blank, so should show invalid format error
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["foo"] = "bar"
        data["baz"] = "qux"
        # Act
        status, result = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert result == data

    def test_missing_all_fields(self):
        # Arrange
        data = {}
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_non_string_field_values_are_treated_as_blank(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["first_name"] = None
        data["last_name"] = 123
        data["email"] = ["foo@bar.com"]
        data["subject"] = {"text": "Betreff"}
        data["message"] = True
        # Act
        status, errors = validate_contact_form(data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib deine E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"

    def test_email_with_leading_and_trailing_spaces_is_trimmed(self, valid_form_data):
        # Arrange
        data = valid_form_data.copy()
        data["email"] = "  anna@example.com  "
        # Act
        status, result = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert result == data

    def test_required_fields_with_leading_and_trailing_spaces_are_trimmed(self, valid_form_data):
        # Arrange
        data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster ",
            "email": "anna@example.com",
            "subject": " Kontakt ",
            "message": " Ich habe eine Frage. ",
            "privacy": "true"
        }
        # Act
        status, result = validate_contact_form(data)
        # Assert
        assert status == "ok"
        assert result == data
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
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    @pytest.mark.parametrize(
        "missing_field,expected_error",
        [
            ("first_name", "Bitte gib deinen Vornamen ein"),
            ("last_name", "Bitte gib deinen Nachnamen ein"),
            ("email", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "Bitte gib einen Betreff ein"),
            ("message", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_missing_required_fields(self, valid_form_data, missing_field, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop(missing_field)
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors[missing_field] == expected_error
        # Privacy should not be in errors if present and valid
        if missing_field != "privacy":
            assert "privacy" not in errors

    @pytest.mark.parametrize(
        "field,blank_value,expected_error",
        [
            ("first_name", "   ", "Bitte gib deinen Vornamen ein"),
            ("last_name", "\t", "Bitte gib deinen Nachnamen ein"),
            ("email", " ", "Bitte gib eine gültige E-Mail-Adresse ein"),
            ("subject", "\n", "Bitte gib einen Betreff ein"),
            ("message", "", "Bitte gib eine Nachricht ein"),
        ]
    )
    def test_blank_fields(self, valid_form_data, field, blank_value, expected_error):
        # Arrange
        input_data = valid_form_data.copy()
        input_data[field] = blank_value
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors[field] == expected_error

    @pytest.mark.parametrize(
        "invalid_email",
        [
            "notanemail",
            "foo@bar",
            "foo@bar.",
            "foo@.com",
            "foo@bar,com",
            "foo bar@example.com",
            "foo@bar@baz.com",
            "foo@bar..com",
            "foo@bar .com",
            "@example.com",
            "foo@",
            "foo@.com",
            "foo@com",
            "foo@bar.c",
            "foo@bar#com"
        ]
    )
    def test_invalid_email_format(self, valid_form_data, invalid_email):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = invalid_email
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"

    def test_email_blank_does_not_trigger_regex_error(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["email"] = "   "
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        # Should not include regex error, only blank error

    @pytest.mark.parametrize(
        "privacy_value",
        [
            "", "false", "False", "TRUE", "True", "1", "yes", None, "0", "tru", "tr ue"
        ]
    )
    def test_invalid_privacy_values(self, valid_form_data, privacy_value):
        # Arrange
        input_data = valid_form_data.copy()
        if privacy_value is None:
            input_data.pop("privacy")
        else:
            input_data["privacy"] = privacy_value
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_missing_privacy_field(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data.pop("privacy")
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"

    def test_multiple_errors_returned(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = " "
        input_data["email"] = "notanemail"
        input_data["privacy"] = "false"
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        # Email should be format error, not blank error
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert len(errors) == 3

    def test_all_fields_blank(self, valid_form_data):
        # Arrange
        input_data = {k: "   " for k in valid_form_data}
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert errors["first_name"] == "Bitte gib deinen Vornamen ein"
        assert errors["last_name"] == "Bitte gib deinen Nachnamen ein"
        assert errors["email"] == "Bitte gib eine gültige E-Mail-Adresse ein"
        assert errors["subject"] == "Bitte gib einen Betreff ein"
        assert errors["message"] == "Bitte gib eine Nachricht ein"
        assert errors["privacy"] == "Bitte bestätige die Datenschutzrichtlinie"
        assert len(errors) == 6

    def test_unknown_fields_are_ignored(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["foo"] = "bar"
        input_data["baz"] = "qux"
        # Act
        result = validate_contact_form(input_data)
        # Assert
        assert result == ("ok", input_data)

    def test_returns_exact_same_input_on_success(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        # Act
        status, returned_data = validate_contact_form(input_data)
        # Assert
        assert status == "ok"
        assert returned_data is input_data or returned_data == input_data

    def test_error_map_contains_only_failed_fields(self, valid_form_data):
        # Arrange
        input_data = valid_form_data.copy()
        input_data["first_name"] = ""
        input_data["privacy"] = "false"
        # Act
        status, errors = validate_contact_form(input_data)
        # Assert
        assert status == "error"
        assert set(errors.keys()) == {"first_name", "privacy"}
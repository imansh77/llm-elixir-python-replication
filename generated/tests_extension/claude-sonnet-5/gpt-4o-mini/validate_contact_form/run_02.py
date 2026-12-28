import pytest
from implementation import validate_contact_form


class TestValidateContactFormSuccess:
    """Tests for the happy path where all fields are valid."""

    def test_valid_form_returns_ok_and_input_data(self):
        # Arrange
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }

        # Act
        status, result = validate_contact_form(form_data)

        # Assert
        assert status == "ok"
        assert result == form_data

    def test_valid_form_returns_same_object_unmodified(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }
        original_copy = dict(form_data)

        # Act
        status, result = validate_contact_form(form_data)

        # Assert
        assert status == "ok"
        assert result is form_data
        assert form_data == original_copy

    def test_valid_form_ignores_unknown_fields(self):
        # Arrange
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true",
            "unexpected_field": "some value"
        }

        # Act
        status, result = validate_contact_form(form_data)

        # Assert
        assert status == "ok"
        assert result == form_data

    def test_valid_form_with_leading_trailing_whitespace_in_fields(self):
        # Arrange
        form_data = {
            "first_name": "  Anna  ",
            "last_name": "  Muster  ",
            "email": "  anna@example.com  ",
            "subject": "  Kontakt  ",
            "message": "  Ich habe eine Frage.  ",
            "privacy": "true"
        }

        # Act
        status, result = validate_contact_form(form_data)

        # Assert
        assert status == "ok"
        assert result == form_data


class TestValidateContactFormMissingFields:
    """Tests for missing required fields."""

    def test_empty_dict_returns_all_errors(self):
        # Arrange
        form_data = {}

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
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
        # Arrange
        form_data = {
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_missing_last_name_only(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_missing_subject_only(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_missing_message_only(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_missing_email_only(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    def test_missing_privacy_only(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormBlankFields:
    """Tests for fields present but blank or whitespace-only."""

    def test_blank_first_name(self):
        # Arrange
        form_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_first_name(self):
        # Arrange
        form_data = {
            "first_name": "   ",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_whitespace_only_last_name(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "\t\n  ",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"last_name": "Bitte gib deinen Nachnamen ein"}

    def test_whitespace_only_subject(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "   ",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"subject": "Bitte gib einen Betreff ein"}

    def test_whitespace_only_message(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "     ",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"message": "Bitte gib eine Nachricht ein"}

    def test_whitespace_only_email_treated_as_blank_not_invalid_format(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "   ",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}
        assert len(errors) == 1


class TestValidateContactFormEmailFormat:
    """Tests for email regex format validation."""

    @pytest.mark.parametrize("invalid_email", [
        "notanemail",
        "missing_at_sign.com",
        "double@@domain.com",
        "no_domain@",
        "@no_local_part.com",
        "no_dot@domain",
        "spaces in@email.com",
        "email@domain space.com",
        "email@domain.",
    ])
    def test_invalid_email_formats_return_error(self, invalid_email):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": invalid_email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"email": "Bitte gib eine gültige E-Mail-Adresse ein"}

    @pytest.mark.parametrize("valid_email", [
        "john@example.com",
        "jane.doe@example.co.uk",
        "user+tag@sub.domain.com",
        "a@b.co",
        "first.last@company-name.org",
    ])
    def test_valid_email_formats_pass(self, valid_email):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": valid_email,
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, result = validate_contact_form(form_data)

        # Assert
        assert status == "ok"
        assert result == form_data

    def test_email_with_only_whitespace_around_valid_email_passes(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "  john@example.com  ",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, result = validate_contact_form(form_data)

        # Assert
        assert status == "ok"


class TestValidateContactFormPrivacy:
    """Tests for the privacy agreement field."""

    def test_privacy_false_returns_error(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "false"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    @pytest.mark.parametrize("privacy_value", [
        "True",
        "TRUE",
        "1",
        "yes",
        "on",
        " true",
        "true ",
        "",
        "false",
    ])
    def test_privacy_variants_that_are_not_exact_true_fail(self, privacy_value):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": privacy_value
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        # Note: " true" and "true " get stripped to "true" and thus pass.
        stripped = privacy_value.strip()
        if stripped == "true":
            assert status == "ok"
        else:
            assert status == "error"
            assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}

    def test_privacy_exact_true_passes(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, result = validate_contact_form(form_data)

        # Assert
        assert status == "ok"

    def test_privacy_missing_returns_error(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"privacy": "Bitte bestätige die Datenschutzrichtlinie"}


class TestValidateContactFormMultipleErrors:
    """Tests for scenarios with multiple simultaneous validation failures."""

    def test_all_fields_missing_and_privacy_false(self):
        # Arrange
        form_data = {"email": "notanemail", "privacy": "false"}

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {
            "first_name": "Bitte gib deinen Vornamen ein",
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }

    def test_first_name_blank_with_privacy_true(self):
        # Arrange
        form_data = {
            "first_name": "",
            "last_name": "Doe",
            "email": "john@example.com",
            "subject": "Frage",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {"first_name": "Bitte gib deinen Vornamen ein"}

    def test_invalid_email_and_missing_subject(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "Doe",
            "email": "bademail",
            "message": "Hallo!",
            "privacy": "true"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "subject": "Bitte gib einen Betreff ein"
        }

    def test_three_simultaneous_errors(self):
        # Arrange
        form_data = {
            "first_name": "John",
            "last_name": "",
            "email": "invalid-email",
            "subject": "Frage",
            "message": "",
            "privacy": "false"
        }

        # Act
        status, errors = validate_contact_form(form_data)

        # Assert
        assert status == "error"
        assert errors == {
            "last_name": "Bitte gib deinen Nachnamen ein",
            "email": "Bitte gib eine gültige E-Mail-Adresse ein",
            "message": "Bitte gib eine Nachricht ein",
            "privacy": "Bitte bestätige die Datenschutzrichtlinie"
        }


class TestValidateContactFormReturnTypes:
    """Tests verifying the structure and types of return values."""

    def test_success_returns_tuple_of_length_two(self):
        # Arrange
        form_data = {
            "first_name": "Anna",
            "last_name": "Muster",
            "email": "anna@example.com",
            "subject": "Kontakt",
            "message": "Ich habe eine Frage.",
            "privacy": "true"
        }

        # Act
        result = validate_contact_form(form_data)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "ok"
        assert isinstance(result[1], dict)

    def test_error_returns_tuple_of_length_two(self):
        # Arrange
        form_data = {}

        # Act
        result = validate_contact_form(form_data)

        # Assert
        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "error"
        assert isinstance(result[1], dict)

    def test_error_map_values_are_strings(self):
        # Arrange
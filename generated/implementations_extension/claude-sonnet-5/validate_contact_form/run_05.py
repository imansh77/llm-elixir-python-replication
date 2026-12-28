"""Module for validating contact form input data."""
import re

EMAIL_REGEX = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

REQUIRED_FIELD_MESSAGES = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib deine E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
}

EMAIL_INVALID_MESSAGE = "Bitte gib eine gültige E-Mail-Adresse ein"
PRIVACY_MESSAGE = "Bitte bestätige die Datenschutzrichtlinie"


def validate_contact_form(form_data: dict) -> tuple[str, dict]:
    """Validates contact form input for required fields, formatting, and privacy agreement.

    Args:
        form_data: A dict with string keys and string values representing
            the submitted contact form fields.

    Returns:
        A tuple ("ok", form_data) if all validations pass, or
        ("error", error_map) with field-specific German error messages
        if any validation fails.
    """
    errors: dict[str, str] = {}

    for field, message in REQUIRED_FIELD_MESSAGES.items():
        value = form_data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            errors[field] = message
        elif field == "email" and not EMAIL_REGEX.match(value.strip()):
            errors[field] = EMAIL_INVALID_MESSAGE

    if form_data.get("privacy") != "true":
        errors["privacy"] = PRIVACY_MESSAGE

    if errors:
        return "error", errors

    return "ok", form_data
"""Module for validating contact form input."""
import re

EMAIL_REGEX = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

FIELD_ERROR_MESSAGES = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib deine E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
}

EMAIL_INVALID_MESSAGE = "Bitte gib eine gültige E-Mail-Adresse ein"
PRIVACY_ERROR_MESSAGE = "Bitte bestätige die Datenschutzrichtlinie"


def validate_contact_form(form_data: dict) -> tuple[str, dict]:
    """Validates contact form input for required fields, formatting, and privacy agreement.

    Args:
        form_data: A dict with string keys and string values containing form input.

    Returns:
        A tuple of ("ok", form_data) if valid, or ("error", error_map) if invalid.
    """
    errors: dict[str, str] = {}

    for field, message in FIELD_ERROR_MESSAGES.items():
        value = form_data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            errors[field] = message
        elif field == "email" and not EMAIL_REGEX.match(value.strip()):
            errors[field] = EMAIL_INVALID_MESSAGE

    if form_data.get("privacy") != "true":
        errors["privacy"] = PRIVACY_ERROR_MESSAGE

    if errors:
        return ("error", errors)

    return ("ok", form_data)
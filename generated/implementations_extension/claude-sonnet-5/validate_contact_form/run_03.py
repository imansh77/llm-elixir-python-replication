"""Module for validating contact form input."""

import re

EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

BLANK_FIELD_MESSAGES = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib deine E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
}

INVALID_EMAIL_MESSAGE = "Bitte gib eine gültige E-Mail-Adresse ein"
PRIVACY_MESSAGE = "Bitte bestätige die Datenschutzrichtlinie"


def validate_contact_form(form_data: dict[str, str]) -> tuple[str, dict[str, str]]:
    """Validates contact form input.

    Args:
        form_data: A dict with string keys and string values representing
            the submitted contact form fields.

    Returns:
        A tuple of ("ok", form_data) if validation succeeds, or
        ("error", error_map) if any field fails validation.
    """
    errors: dict[str, str] = {}

    for field, message in BLANK_FIELD_MESSAGES.items():
        value = form_data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            errors[field] = message
        elif field == "email" and not EMAIL_PATTERN.match(value.strip()):
            errors[field] = INVALID_EMAIL_MESSAGE

    if form_data.get("privacy") != "true":
        errors["privacy"] = PRIVACY_MESSAGE

    if errors:
        return "error", errors

    return "ok", form_data
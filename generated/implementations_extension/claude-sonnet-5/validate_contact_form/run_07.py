"""Contact form validation module.

Provides backend-safe validation for contact form submissions, checking
required fields, email format, and privacy agreement.
"""

import re

EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

REQUIRED_FIELD_MESSAGES = {
    "first_name": "Bitte gib deinen Vornamen ein",
    "last_name": "Bitte gib deinen Nachnamen ein",
    "email": "Bitte gib deine E-Mail-Adresse ein",
    "subject": "Bitte gib einen Betreff ein",
    "message": "Bitte gib eine Nachricht ein",
}

EMAIL_INVALID_MESSAGE = "Bitte gib eine gültige E-Mail-Adresse ein"
PRIVACY_MESSAGE = "Bitte bestätige die Datenschutzrichtlinie"


def validate_contact_form(form_data: dict[str, str]) -> tuple[str, dict[str, str]]:
    """Validates contact form input data.

    Args:
        form_data: Dict containing form fields such as first_name, last_name,
            email, subject, message, and privacy.

    Returns:
        A tuple of ("ok", form_data) if validation passes, or
        ("error", error_map) with field-specific German error messages
        if validation fails.
    """
    errors: dict[str, str] = {}

    for field, message in REQUIRED_FIELD_MESSAGES.items():
        value = form_data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            errors[field] = message
        elif field == "email" and not EMAIL_PATTERN.match(value.strip()):
            errors[field] = EMAIL_INVALID_MESSAGE

    privacy_value = form_data.get("privacy", "")
    if privacy_value != "true":
        errors["privacy"] = PRIVACY_MESSAGE

    if errors:
        return ("error", errors)

    return ("ok", form_data)
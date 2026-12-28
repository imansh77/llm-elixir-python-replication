import re
from typing import Dict, Tuple, Literal

def validate_contact_form(form_data: Dict[str, str]) -> Tuple[Literal["ok", "error"], Dict[str, str]]:
    error_map = {}
    expected_fields = ["first_name", "last_name", "email", "subject", "message", "privacy"]
    email_regex = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"

    for field in expected_fields:
        if field not in form_data or not form_data[field].strip():
            error_map[field] = _get_blank_error_message(field)

    if "email" in form_data and form_data["email"].strip() and not re.match(email_regex, form_data["email"].strip()):
        error_map["email"] = "Bitte gib eine gültige E-Mail-Adresse ein"

    if "privacy" in form_data and form_data["privacy"] != "true":
        error_map["privacy"] = "Bitte bestätige die Datenschutzrichtlinie"

    if error_map:
        return ("error", error_map)
    else:
        return ("ok", form_data)


def _get_blank_error_message(field: str) -> str:
    error_messages = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib deine E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }
    return error_messages.get(field, "Dieses Feld ist erforderlich")
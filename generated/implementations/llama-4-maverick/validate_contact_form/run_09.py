import re
from typing import Dict, Tuple, Literal

def validate_contact_form(form_data: Dict[str, str]) -> Tuple[Literal["ok", "error"], Dict[str, str]]:
    expected_fields = {"first_name", "last_name", "email", "subject", "message", "privacy"}
    error_map: Dict[str, str] = {}

    for field in expected_fields:
        if field not in form_data or not form_data[field].strip():
            error_map[field] = _get_blank_error_message(field)

    if "email" in expected_fields and "email" not in error_map and not _is_valid_email(form_data["email"]):
        error_map["email"] = "Bitte gib eine gültige E-Mail-Adresse ein"

    if "privacy" in expected_fields and form_data.get("privacy") != "true":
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


def _is_valid_email(email: str) -> bool:
    pattern = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"
    return bool(re.match(pattern, email))
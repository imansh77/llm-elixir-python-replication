import re
from typing import Dict, Tuple, Literal

def validate_contact_form(form_data: Dict[str, str]) -> Tuple[Literal["ok", "error"], Dict[str, str]]:
    error_map = {}
    expected_fields = ["first_name", "last_name", "email", "subject", "message", "privacy"]
    error_messages = {
        "first_name": "Bitte gib deinen Vornamen ein",
        "last_name": "Bitte gib deinen Nachnamen ein",
        "email": "Bitte gib eine gültige E-Mail-Adresse ein",
        "subject": "Bitte gib einen Betreff ein",
        "message": "Bitte gib eine Nachricht ein",
        "privacy": "Bitte bestätige die Datenschutzrichtlinie"
    }

    for field in expected_fields:
        if field not in form_data or not form_data[field].strip():
            error_map[field] = error_messages[field]

    if "email" in form_data and form_data["email"].strip() and not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", form_data["email"].strip()):
        error_map["email"] = error_messages["email"]

    if "privacy" in form_data and form_data["privacy"] != "true":
        error_map["privacy"] = error_messages["privacy"]

    if error_map:
        return ("error", error_map)
    else:
        return ("ok", form_data)
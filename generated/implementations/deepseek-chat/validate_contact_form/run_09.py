import re

def validate_contact_form(form_data: dict) -> tuple:
    error_map = {}
    required_fields = ["first_name", "last_name", "email", "subject", "message", "privacy"]
    
    for field in required_fields:
        if field not in form_data or not form_data[field].strip():
            if field == "first_name":
                error_map[field] = "Bitte gib deinen Vornamen ein"
            elif field == "last_name":
                error_map[field] = "Bitte gib deinen Nachnamen ein"
            elif field == "email":
                error_map[field] = "Bitte gib deine E-Mail-Adresse ein"
            elif field == "subject":
                error_map[field] = "Bitte gib einen Betreff ein"
            elif field == "message":
                error_map[field] = "Bitte gib eine Nachricht ein"
            elif field == "privacy":
                error_map[field] = "Bitte bestätige die Datenschutzrichtlinie"
    
    email = form_data.get("email", "").strip()
    if email and not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email):
        error_map["email"] = "Bitte gib eine gültige E-Mail-Adresse ein"
    
    privacy = form_data.get("privacy", "").strip()
    if privacy != "true":
        error_map["privacy"] = "Bitte bestätige die Datenschutzrichtlinie"
    
    if error_map:
        return ("error", error_map)
    else:
        return ("ok", form_data)
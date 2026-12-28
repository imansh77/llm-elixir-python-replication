import re

def validate_contact_form(form_data: dict) -> tuple[str, dict]:
    required_fields = ["first_name", "last_name", "email", "subject", "message", "privacy"]
    error_map = {}
    
    for field in required_fields:
        if field not in form_data or not form_data[field].strip():
            error_map[field] = f"Bitte gib deinen {field.replace('_', ' ')} ein"
    
    if "email" in form_data and form_data["email"].strip():
        email_pattern = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"
        if not re.match(email_pattern, form_data["email"]):
            error_map["email"] = "Bitte gib eine gültige E-Mail-Adresse ein"
    
    if "privacy" in form_data and form_data["privacy"] != "true":
        error_map["privacy"] = "Bitte bestätige die Datenschutzrichtlinie"
    
    if error_map:
        return ("error", error_map)
    else:
        return ("ok", form_data)
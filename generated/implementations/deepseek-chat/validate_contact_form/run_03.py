import re
from typing import Tuple, Dict, Union

def validate_contact_form(form_data: Dict[str, str]) -> Tuple[str, Union[Dict[str, str], Dict[str, str]]]:
    error_map = {}
    required_fields = ['first_name', 'last_name', 'email', 'subject', 'message', 'privacy']
    
    # Check for missing or blank fields
    for field in required_fields:
        if field not in form_data or not form_data[field].strip():
            if field == 'first_name':
                error_map[field] = 'Bitte gib deinen Vornamen ein'
            elif field == 'last_name':
                error_map[field] = 'Bitte gib deinen Nachnamen ein'
            elif field == 'email':
                error_map[field] = 'Bitte gib eine gültige E-Mail-Adresse ein'
            elif field == 'subject':
                error_map[field] = 'Bitte gib einen Betreff ein'
            elif field == 'message':
                error_map[field] = 'Bitte gib eine Nachricht ein'
            elif field == 'privacy':
                error_map[field] = 'Bitte bestätige die Datenschutzrichtlinie'
    
    # Validate email format if not empty
    if 'email' in form_data and form_data['email'].strip():
        email_regex = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
        if not re.fullmatch(email_regex, form_data['email']):
            error_map['email'] = 'Bitte gib eine gültige E-Mail-Adresse ein'
    
    # Validate privacy
    if 'privacy' in form_data and form_data['privacy'] != 'true':
        error_map['privacy'] = 'Bitte bestätige die Datenschutzrichtlinie'
    
    if error_map:
        return ('error', error_map)
    return ('ok', form_data)
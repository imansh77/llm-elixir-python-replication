import re
from typing import Tuple, Dict, Union

def validate_password(password: Union[str, None]) -> Tuple[str, Union[Dict[str, str], Dict[str, list]]]:
    error_map = {}

    if password is None:
        error_map['password'] = ["can't be blank"]
    elif not isinstance(password, str):
        error_map['password'] = ["must be a string"]
    else:
        if len(password) < 12 or len(password) > 72:
            error_map.setdefault('password', []).append('should be between 12 and 72 character(s)')
        
        if not re.search(r'[a-z]', password):
            error_map.setdefault('password', []).append('at least one lower case character')
        
        if not re.search(r'[A-Z]', password):
            error_map.setdefault('password', []).append('at least one upper case character')
        
        if not re.search(r'[!?@#$%^&*_0-9]', password):
            error_map.setdefault('password', []).append('at least one digit or punctuation character')

    if error_map:
        return 'error', error_map
    
    return 'ok', {'password': password}
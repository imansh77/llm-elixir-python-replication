import re
from typing import Optional, Tuple, Dict, List, Union

def validate_password(password: Optional[str]) -> Tuple[str, Union[Dict[str, str], Dict[str, List[str]]]]:
    error_map: Dict[str, List[str]] = {"password": []}
    
    if password is None:
        error_map["password"].append("can't be blank")
    else:
        if len(password) < 12 or len(password) > 72:
            error_map["password"].append("should be at least 12 character(s) and at most 72")
        
        checks = [
            (r'[a-z]', "at least one lower case character"),
            (r'[A-Z]', "at least one upper case character"),
            (r'[!?@#$%^&*_0-9]', "at least one digit or punctuation character")
        ]
        
        for pattern, message in checks:
            if not re.search(pattern, password):
                error_map["password"].append(message)
    
    if error_map["password"]:
        return ("error", error_map)
    else:
        return ("ok", {"password": password})
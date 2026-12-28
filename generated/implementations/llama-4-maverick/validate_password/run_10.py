import re
from typing import Tuple, Dict, List, Optional, Union

def validate_password(password: Optional[str]) -> Tuple[str, Dict[str, Union[str, List[str]]]]:
    error_map: Dict[str, List[str]] = {}
    errors: List[str] = []

    if password is None:
        errors.append("can't be blank")
    else:
        if not (12 <= len(password) <= 72):
            errors.append("should be between 12 and 72 character(s)")
        
        if not re.search(r"[a-z]", password):
            errors.append("at least one lower case character")
        
        if not re.search(r"[A-Z]", password):
            errors.append("at least one upper case character")
        
        if not re.search(r"[!?@#$%^&*_0-9]", password):
            errors.append("at least one digit or punctuation character")

    if errors:
        error_map["password"] = errors
        return ("error", error_map)
    else:
        return ("ok", {"password": password})
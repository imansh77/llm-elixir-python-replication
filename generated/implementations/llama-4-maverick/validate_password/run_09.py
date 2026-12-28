import re
from typing import Tuple, Dict, List, Union

def validate_password(password: Union[str, None]) -> Tuple[str, Dict[str, Union[str, List[str]]]]:
    error_map: Dict[str, List[str]] = {}
    errors: List[str] = []

    if password is None:
        errors.append("can't be blank")
    elif not isinstance(password, str):
        errors.append("must be a string")
    else:
        if len(password) < 12:
            errors.append("should be at least 12 character(s)")
        elif len(password) > 72:
            errors.append("should be at most 72 character(s)")
        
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
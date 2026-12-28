from typing import Tuple, Dict, List, Optional
import re

def validate_password(password: Optional[str]) -> Tuple[str, Dict[str, List[str]]]:
    error_map: Dict[str, List[str]] = {"password": []}
    
    if password is None:
        error_map["password"].append("can't be blank")
        return ("error", error_map)
    
    if not isinstance(password, str):
        error_map["password"].append("must be a string")
        return ("error", error_map)
    
    if len(password) < 12 or len(password) > 72:
        error_map["password"].append("should be at least 12 character(s) and at most 72 character(s)")
    
    if not re.search(r'[a-z]', password):
        error_map["password"].append("at least one lower case character")
    
    if not re.search(r'[A-Z]', password):
        error_map["password"].append("at least one upper case character")
    
    if not re.search(r'[!?@#$%^&*_0-9]', password):
        error_map["password"].append("at least one digit or punctuation character")
    
    if error_map["password"]:
        return ("error", error_map)
    
    return ("ok", {"password": password})
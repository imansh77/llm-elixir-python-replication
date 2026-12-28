import re
from typing import Tuple, Dict, Union, List

def validate_password(password: Union[str, None]) -> Tuple[str, Union[Dict[str, List[str]], Dict[str, str]]]:
    error_map: Dict[str, List[str]] = {"password": []}
    
    if password is None:
        error_map["password"].append("can't be blank")
        return ("error", error_map)
    
    if not isinstance(password, str):
        error_map["password"].append("must be a string")
        return ("error", error_map)
    
    if len(password) < 12:
        error_map["password"].append("should be at least 12 character(s)")
    
    if len(password) > 72:
        error_map["password"].append("should be at most 72 character(s)")
    
    # Check for at least one lowercase letter
    if not re.search(r'[a-z]', password):
        error_map["password"].append("at least one lower case character")
    
    # Check for at least one uppercase letter
    if not re.search(r'[A-Z]', password):
        error_map["password"].append("at least one upper case character")
    
    # Check for at least one digit or punctuation
    if not re.search(r'[\d!?#@$%^&*_]', password):
        error_map["password"].append("at least one digit or punctuation character")
    
    if error_map["password"]:
        return ("error", error_map)
    
    return ("ok", {"password": password})
import re
from typing import Optional, Union, Tuple, Dict, List

def validate_password(password: Optional[str]) -> Tuple[str, Union[Dict[str, str], Dict[str, List[str]]]]:
    error_map: Dict[str, List[str]] = {"password": []}
    
    if password is None:
        error_map["password"].append("can't be blank")
        return ("error", error_map)
    
    if not isinstance(password, str):
        error_map["password"].append("must be a string")
        return ("error", error_map)
    
    if len(password) < 12:
        error_map["password"].append("should be at least 12 character(s)")
    elif len(password) > 72:
        error_map["password"].append("should be at most 72 character(s)")
    
    lowercase_re = re.compile(r'[a-z]')
    uppercase_re = re.compile(r'[A-Z]')
    digit_punct_re = re.compile(r'[!?@#$%^&*_0-9]')
    
    has_lower = lowercase_re.search(password)
    has_upper = uppercase_re.search(password)
    has_digit_punct = digit_punct_re.search(password)
    
    if not has_lower:
        error_map["password"].append("at least one lower case character")
    if not has_upper:
        error_map["password"].append("at least one upper case character")
    if not has_digit_punct:
        error_map["password"].append("at least one digit or punctuation character")
    
    if error_map["password"]:
        return ("error", error_map)
    else:
        return ("ok", {"password": password})
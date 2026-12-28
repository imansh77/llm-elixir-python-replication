import json
import re
import unicodedata
from pathlib import Path
from typing import Optional, Union, Dict, List

def slugify(
    string: str,
    *,
    separator: str = "-",
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None
) -> Optional[str]:
    """
    Convert a string into a URL-friendly slug.
    
    Args:
        string: Input text to convert.
        separator: Character(s) used to replace spaces between words.
        lowercase: Whether to convert the result to lowercase.
        truncate: Maximum length of the slug.
        ignore: Characters to preserve in the output.
    
    Returns:
        URL-friendly slug or None if no valid slug could be generated.
    """
    if not string:
        return None

    # Load transliteration data
    lookup_path = Path(__file__).parent / "slugify_data.json"
    with open(lookup_path, "r", encoding="utf-8") as f:
        translit_map: Dict[str, str] = json.load(f)

    # Normalize unicode and decompose characters
    normalized = unicodedata.normalize("NFKD", string)
    
    # Process ignored characters
    ignore_chars = set()
    if isinstance(ignore, str):
        ignore_chars.update(ignore)
    elif isinstance(ignore, list):
        ignore_chars.update(ignore)
    
    # Transliterate characters
    result = []
    for char in normalized:
        if char in ignore_chars:
            result.append(char)
            continue
        
        # Skip combining characters (diacritics)
        if unicodedata.category(char).startswith("M"):
            continue
            
        # Transliterate using the lookup map
        codepoint = str(ord(char))
        if codepoint in translit_map:
            result.append(translit_map[codepoint])
        else:
            result.append(char)
    
    processed = "".join(result)
    
    # Convert to ASCII, preserving ignored characters
    cleaned = []
    for char in processed:
        if char in ignore_chars:
            cleaned.append(char)
        else:
            ascii_char = char.encode("ascii", errors="ignore").decode("ascii")
            cleaned.append(ascii_char)
    
    processed = "".join(cleaned)
    
    # Replace non-alphanumeric (and non-ignored) with separator
    pattern = rf"[^\w{'|'.join(re.escape(c) for c in ignore_chars) if ignore_chars else ''}]+"
    processed = re.sub(pattern, separator, processed)
    
    # Remove leading/trailing separators and collapse duplicates
    processed = re.sub(rf"^{re.escape(separator)}+|{re.escape(separator)}+$", "", processed)
    processed = re.sub(rf"{re.escape(separator)}+", separator, processed)
    
    # Handle casing
    if lowercase:
        processed = processed.lower()
    
    # Truncate if requested
    if truncate is not None:
        words = processed.split(separator)
        truncated = []
        remaining = truncate
        
        for word in words:
            if not word:
                continue
            if len(word) <= remaining - (len(truncated) if truncated else 0):
                truncated.append(word)
            else:
                break
        
        processed = separator.join(truncated) if truncated else ""
    
    return processed if processed else None
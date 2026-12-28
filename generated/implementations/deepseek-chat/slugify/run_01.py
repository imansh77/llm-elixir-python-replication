import json
import re
import unicodedata
from pathlib import Path
from typing import Optional, Union, List, Dict

def slugify(
    string: str,
    *,
    separator: str = "-",
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None,
) -> Optional[str]:
    """
    Convert a string into a URL-friendly slug.
    
    Args:
        string: The input text to transform.
        separator: Character(s) used to replace spaces between words.
        lowercase: Convert the result to lowercase.
        truncate: Maximum length of the slug, truncating without breaking words.
        ignore: Characters to preserve in the slug and skip during cleanup.
    
    Returns:
        A slugified string containing only alphanumerics and the separator,
        or None if no valid slug can be generated.
    """
    if not string:
        return None

    # Load transliteration data
    lookup_file = Path("slugify_data.json")
    if lookup_file.exists():
        with open(lookup_file, "r", encoding="utf-8") as f:
            translit_map: Dict[str, str] = json.load(f)
    else:
        translit_map = {}

    # Normalize ignored characters
    ignored_chars = set()
    if ignore:
        if isinstance(ignore, str):
            ignored_chars.update(ignore)
        else:
            ignored_chars.update(ignore)
        # Normalize ignored characters to their canonical forms
        ignored_chars = {unicodedata.normalize("NFKC", char) for char in ignored_chars}

    # Process string
    normalized = unicodedata.normalize("NFKC", string)
    transliterated = []
    for char in normalized:
        code_point = str(ord(char))
        if char in ignored_chars:
            transliterated.append(char)
        elif code_point in translit_map:
            transliterated.append(translit_map[code_point])
        else:
            transliterated.append(char)

    transliterated_str = "".join(transliterated)

    # Replace non-alphanumeric (excluding ignored chars) and separators
    pattern = rf"[^\w\s{re.escape(separator)}]"
    if ignored_chars:
        ignored_pattern = "|".join(re.escape(c) for c in ignored_chars)
        pattern = rf"(?:{pattern}|(?!{ignored_pattern}).)"

    slug = re.sub(pattern, "", transliterated_str)

    # Replace whitespace with separator
    slug = re.sub(r"\s+", separator, slug.strip())

    # Remove consecutive separators and trim leading/trailing separators
    slug = re.sub(rf"{re.escape(separator)}+", separator, slug).strip(separator)

    if not slug:
        return None

    # Apply casing
    if lowercase:
        slug = slug.lower()

    # Truncate without splitting words
    if truncate is not None and truncate > 0:
        parts = slug.split(separator)
        truncated = []
        length = 0
        for part in parts:
            if length + len(part) + (1 if truncated else 0) <= truncate:
                truncated.append(part)
                length += len(part) + (1 if truncated else 0)
            else:
                break
        slug = separator.join(truncated) if truncated else None

    return slug if slug else None
import json
import re
import unicodedata
from pathlib import Path
from typing import Optional, Union, List, Dict

# Load transliteration data from JSON file
def _load_transliteration_data() -> Dict[str, str]:
    data_path = Path("slugify_data.json")
    if not data_path.exists():
        return {}
    with open(data_path, encoding="utf-8") as f:
        return json.load(f)

_TRANSLITERATION_MAP = _load_transliteration_data()

def _transliterate_char(char: str) -> str:
    codepoint = str(ord(char))
    return _TRANSLITERATION_MAP.get(codepoint, char)

def _transliterate(text: str) -> str:
    return "".join(_transliterate_char(c) for c in text)

def slugify(
    string: str,
    *,
    separator: str = "-",
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None,
) -> Optional[str]:
    if not string:
        return None

    # Handle ignore characters
    ignore_chars = set()
    if ignore is not None:
        if isinstance(ignore, str):
            ignore_chars.update(ignore)
        else:
            ignore_chars.update(ignore)

    # Normalize Unicode (NFKC form combines compatibility decomposition)
    normalized = unicodedata.normalize("NFKC", string)

    # Transliterate non-ASCII characters
    transliterated = _transliterate(normalized)

    # Process each character
    cleaned_chars = []
    for char in transliterated:
        if char in ignore_chars:
            cleaned_chars.append(char)
            continue

        # Replace whitespace with separator (handled later)
        if char.isspace():
            cleaned_chars.append(" ")
            continue

        # Remove punctuation and symbols unless explicitly ignored
        if unicodedata.category(char).startswith(("P", "S")):
            continue

        cleaned_chars.append(char)

    # Join and clean up whitespace
    cleaned = "".join(cleaned_chars)
    cleaned = re.sub(r"\s+", " ", cleaned.strip())

    if not cleaned:
        return None

    # Handle casing
    if lowercase:
        cleaned = cleaned.lower()

    # Replace whitespace with separator
    slug = re.sub(r"\s+", separator, cleaned)

    # Apply truncation if needed
    if truncate is not None and truncate > 0:
        slug = slug[:truncate]
        # Don't end with a separator
        if slug.endswith(separator):
            slug = slug[:-len(separator)]

    # Final validation - must contain at least one alphanumeric character
    if not re.search(r"[a-zA-Z0-9]", slug):
        return None

    return slug if slug else None
import json
import unicodedata
import os
from typing import Optional, Union, List, Dict

# Load transliteration data from JSON file
def _load_transliteration_data() -> Dict[str, str]:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, 'slugify_data.json')
    with open(data_path, 'r', encoding='utf-8') as f:
        return json.load(f)

_TRANSLITERATION_MAP = _load_transliteration_data()

def slugify(
    string: str,
    *,
    separator: str = "-",
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None
) -> Optional[str]:
    """Convert a string to a URL-friendly slug."""
    if not string:
        return None

    # Normalize string to NFKD form for better Unicode handling
    normalized = unicodedata.normalize('NFKD', string)

    # Handle ignore list - split characters we should preserve
    ignore_chars = set(ignore if isinstance(ignore, list) else [ignore]) if ignore else set()

    # Process each character through transliteration and cleanup
    cleaned_chars = []
    for char in normalized:
        if char in ignore_chars:
            cleaned_chars.append(char)
            continue

        # Replace character via transliteration map if available
        codepoint = str(ord(char))
        if codepoint in _TRANSLITERATION_MAP:
            cleaned_chars.append(_TRANSLITERATION_MAP[codepoint])
            continue

        # Handle basic ASCII and whitespace
        category = unicodedata.category(char)
        if category.startswith('L'):  # Letter
            cleaned_chars.append(char)
        elif category.startswith('Nd'):  # Number (decimal)
            cleaned_chars.append(char)
        elif category.startswith('Zs'):  # Space separator
            cleaned_chars.append(' ')
        elif category.startswith('P') and char in ignore_chars:  # Preserved punctuation
            cleaned_chars.append(char)

    # Join and collapse whitespace
    cleaned = ''.join(cleaned_chars)
    words = [word for word in cleaned.split() if word]

    if not words:
        return None

    # Handle casing
    slug = separator.join(words)
    if lowercase:
        slug = slug.lower()

    # Apply truncation if requested
    if truncate is not None and truncate > 0:
        truncated = []
        length = 0
        for word in words:
            word_len = len(word) + (len(separator) if truncated else 0)
            if length + word_len <= truncate:
                truncated.append(word.lower() if lowercase else word)
                length += word_len
            else:
                break
        slug = separator.join(truncated) if truncated else None

    return slug
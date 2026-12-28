import json
import unicodedata
from pathlib import Path
from typing import Optional, Union, List, Dict

def slugify(
    string: str,
    *,
    separator: str = '-',
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None,
) -> Optional[str]:
    """Convert a string to a URL-friendly slug."""
    if not string:
        return None

    # Load transliteration data
    try:
        slugify_data_path = Path('slugify_data.json')
        with slugify_data_path.open('r', encoding='utf-8') as f:
            trans_map = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        trans_map = {}

    # Normalize ignore list
    ignored_chars = set()
    if isinstance(ignore, str):
        ignored_chars.update(ignore)
    elif ignore is not None:
        ignored_chars.update(ignore)

    # Perform transliteration
    translated_parts = []
    for char in string:
        if char in ignored_chars:
            translated_parts.append(char)
            continue

        # Unicode normalization (NFKD form decomposes characters)
        normalized_char = unicodedata.normalize('NFKD', char)
        decomposed_chars = list(normalized_char)

        # Handle each decomposed character
        for dc in decomposed_chars:
            if dc in ignored_chars:
                translated_parts.append(dc)
                continue

            # Check for transliteration in the map
            codepoint = str(ord(dc))
            if codepoint in trans_map:
                replacement = trans_map[codepoint].strip()
                translated_parts.append(replacement)
            else:
                # Keep ASCII alphanumerics, convert others to separator
                if dc.isalnum():
                    translated_parts.append(dc)
                else:
                    translated_parts.append(' ')

    # Rebuild the string
    translated = ''.join(translated_parts)

    # Clean up extra whitespace and separators
    cleaned = []
    prev_was_separator = False
    for char in translated:
        if char == ' ':
            if not prev_was_separator:
                cleaned.append(separator)
                prev_was_separator = True
        elif char == separator:
            if not prev_was_separator:
                cleaned.append(separator)
                prev_was_separator = True
        else:
            cleaned.append(char)
            prev_was_separator = False

    # Join and handle edge cases
    slug = ''.join(cleaned).strip(separator)

    # Apply case transformation
    if lowercase:
        slug = slug.lower()

    # Truncate if needed
    if truncate is not None:
        parts = slug.split(separator)
        truncated_parts = []
        remaining_length = truncate
        for part in parts:
            part_len = len(part)
            if part_len + 1 <= remaining_length:
                truncated_parts.append(part)
                remaining_length -= part_len + 1
            elif part_len <= remaining_length:
                truncated_parts.append(part)
                break
            else:
                break
        slug = separator.join(truncated_parts)

    return slug if slug else None
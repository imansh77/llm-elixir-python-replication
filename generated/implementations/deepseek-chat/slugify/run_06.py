import json
import re
import os
from typing import Optional, Union, List, Dict

def slugify(
    string: str,
    *,
    separator: str = "-",
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None
) -> Optional[str]:
    """
    Converts a string into a URL-friendly slug by transliterating Unicode characters.
    
    Args:
        string: Input text to transform.
        separator: Character(s) used to replace spaces between words. Default: "-".
        lowercase: Whether to convert result to lowercase. Default: True.
        truncate: Maximum length of slug (truncates without breaking words). Optional.
        ignore: Characters to preserve in slug (remain unchanged). Optional.
    
    Returns:
        Slugified string containing alphanumerics and configured separator.
        Returns None if no valid slug can be generated.
    """
    if not string:
        return None

    # Parse ignore list
    ignored_chars = set()
    if ignore is not None:
        if isinstance(ignore, str):
            ignored_chars.add(ignore)
        else:
            ignored_chars.update(ignore)

    # Load transliteration data
    translit_map = {}
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, "slugify_data.json")
    try:
        with open(data_path, encoding='utf-8') as f:
            translit_map = {chr(int(k)): v for k, v in json.load(f).items()}
    except FileNotFoundError:
        pass  # If file doesn't exist, proceed without transliteration

    # Process string
    slug_parts = []
    current_word = []

    for char in string:
        if char in ignored_chars:
            if current_word:
                slug_parts.append(''.join(current_word))
                current_word = []
            slug_parts.append(char)
            continue

        # Transliterate if possible
        replacement = translit_map.get(char, char)

        for repl_char in replacement:
            # Allow ignored chars from transliterated replacements
            if repl_char in ignored_chars:
                if current_word:
                    slug_parts.append(''.join(current_word))
                    current_word = []
                slug_parts.append(repl_char)
                continue

            # Handle alphanumeric vs separator
            if repl_char.isalnum():
                current_word.append(repl_char.lower() if lowercase else repl_char)
            elif current_word:  # Non-alnum ends current word
                slug_parts.append(''.join(current_word))
                current_word = []

    # Add any remaining word
    if current_word:
        slug_parts.append(''.join(current_word))

    # Join with separator and collapse multiples
    slug = separator.join(part for part in slug_parts if part)
    
    # Handle truncation
    if truncate is not None and truncate > 0:
        # Find the last separator before truncation point
        if len(slug) > truncate:
            truncated = slug[:truncate]
            last_sep = truncated.rfind(separator)
            if last_sep > 0:  # Found a separator within truncated part
                slug = truncated[:last_sep]
            else:  # No separator within truncated part
                slug = truncated[:truncate].rstrip(separator)

    # Final cleanup
    slug = slug.strip(separator)
    if not slug:
        return None

    return slug
import json
import os
import unicodedata
from typing import Optional, Union, List

# Load transliteration map once at module load
def _load_transliteration_map() -> dict:
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(data_file, encoding='utf-8') as f:
        return json.load(f)

_TRANSLIT_MAP = _load_transliteration_map()

def slugify(
    string: str,
    *,
    separator: str = '-',
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None
) -> Optional[str]:
    """
    Converts a string to a URL-friendly slug.

    Args:
        string (str): Input text.
        separator (str): Separator for words. Default: '-'.
        lowercase (bool): Convert result to lowercase. Default: True.
        truncate (int, optional): Max length of slug, truncating without breaking words.
        ignore (str or list of str, optional): Characters to preserve.

    Returns:
        str or None: Slugified string or None if no valid slug.
    """
    if not isinstance(string, str):
        raise TypeError('Input must be a string')

    if not isinstance(separator, str) or not separator:
        raise ValueError('Separator must be a non-empty string')

    if ignore is None:
        ignore_set = set()
    elif isinstance(ignore, str):
        ignore_set = set(ignore)
    elif isinstance(ignore, list):
        ignore_set = set(ignore)
    else:
        raise TypeError('ignore must be None, str, or list of str')

    # Normalize Unicode (NFKD) and decompose accents
    normalized = unicodedata.normalize('NFKD', string)

    result_chars = []
    for char in normalized:
        if char in ignore_set:
            result_chars.append(char)
            continue

        cat = unicodedata.category(char)
        if cat.startswith('M'):
            # Skip combining marks unless in ignore
            continue

        if char.isalnum():
            # ASCII alphanumerics
            result_chars.append(char)
        elif ord(char) < 128:
            # ASCII punctuation/space: replace with separator or skip
            if char.isspace():
                result_chars.append(' ')
            # else: skip punctuation unless in ignore
        else:
            # Non-ASCII: try transliteration
            codepoint = str(ord(char))
            translit = _TRANSLIT_MAP.get(codepoint)
            if translit:
                # Only keep alphanumerics and spaces from transliteration
                for tchar in translit:
                    if tchar in ignore_set:
                        result_chars.append(tchar)
                    elif tchar.isalnum():
                        result_chars.append(tchar)
                    elif tchar.isspace():
                        result_chars.append(' ')
                # skip punctuation in transliteration
            # else: skip unknown non-ASCII

    # Join, collapse whitespace, and split into words
    cleaned = ''.join(result_chars)
    words = [w for w in cleaned.strip().split() if w]

    if not words:
        return None

    # Build slug with separator, truncating if needed
    slug_parts = []
    total_len = 0
    sep_len = len(separator)
    for i, word in enumerate(words):
        part = word
        if lowercase:
            part = part.lower()
        # Remove any non-alphanum/ignored chars from word
        filtered = ''.join(
            c for c in part
            if c.isalnum() or c in ignore_set
        )
        if not filtered:
            continue
        # Check truncation
        next_len = total_len + len(filtered)
        if slug_parts:
            next_len += sep_len
        if truncate is not None and next_len > truncate:
            break
        slug_parts.append(filtered)
        total_len = next_len

    if not slug_parts:
        return None

    slug = separator.join(slug_parts)
    if truncate is not None and len(slug) > truncate:
        # Remove trailing separator if truncation cuts at separator
        slug = slug[:truncate].rstrip(separator)
        if not slug:
            return None

    return slug if slug else None
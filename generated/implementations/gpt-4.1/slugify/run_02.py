import json
import os
import unicodedata
from typing import Optional, Dict, Any, List, Set, Union

# Load transliteration map once at module load
def _load_transliteration_map() -> Dict[str, str]:
    data_file = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    try:
        with open(data_file, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        raise RuntimeError('slugify_data.json not found in working directory')
    except json.JSONDecodeError:
        raise RuntimeError('slugify_data.json is not a valid JSON file')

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
        string (str): Input text to transform.
        separator (str): Separator for words. Default: '-'.
        lowercase (bool): Convert result to lowercase. Default: True.
        truncate (int, optional): Max length of slug, truncating without breaking words.
        ignore (str or list of str, optional): Characters to preserve in the slug.

    Returns:
        str or None: Slugified string or None if no valid slug can be generated.
    """
    if not isinstance(string, str):
        raise TypeError('Input must be a string')

    if not isinstance(separator, str) or not separator:
        raise ValueError('Separator must be a non-empty string')

    if ignore is None:
        ignore_set: Set[str] = set()
    elif isinstance(ignore, str):
        ignore_set = set(ignore)
    elif isinstance(ignore, list):
        ignore_set = set(ignore)
    else:
        raise TypeError('ignore must be None, str, or list of str')

    # Normalize input for consistent Unicode handling
    normalized = unicodedata.normalize('NFKC', string)

    result_chars: List[str] = []
    i = 0
    length = len(normalized)
    while i < length:
        char = normalized[i]
        if char in ignore_set:
            result_chars.append(char)
            i += 1
            continue

        codepoint = ord(char)
        if char.isalnum():
            # ASCII alphanumerics: keep as is
            result_chars.append(char)
        elif str(codepoint) in _TRANSLIT_MAP:
            # Transliterate using lookup
            translit = _TRANSLIT_MAP[str(codepoint)]
            # Recursively normalize transliteration result
            for t_char in unicodedata.normalize('NFKC', translit):
                if t_char in ignore_set:
                    result_chars.append(t_char)
                elif t_char.isalnum():
                    result_chars.append(t_char)
                # else: skip punctuation in transliteration
        elif char.isspace():
            # Replace whitespace with a single space for now
            result_chars.append(' ')
        # else: skip punctuation/symbols unless in ignore_set
        i += 1

    # Join and split on whitespace to get words
    cleaned = ''.join(result_chars)
    words = [w for w in cleaned.strip().split() if w]

    if not words:
        return None

    # Join with separator
    slug = separator.join(words)

    if lowercase:
        slug = slug.lower()

    # Remove any character not alphanumeric, separator, or in ignore_set
    allowed = set(separator)
    allowed.update(ignore_set)
    slug_cleaned = []
    for c in slug:
        if c.isalnum() or c in allowed:
            slug_cleaned.append(c)
        # else: skip

    slug = ''.join(slug_cleaned)

    # Remove repeated separators
    while separator * 2 in slug:
        slug = slug.replace(separator * 2, separator)

    # Remove leading/trailing separators
    slug = slug.strip(separator)

    if not slug:
        return None

    # Truncate without breaking words
    if truncate is not None:
        if not isinstance(truncate, int) or truncate < 1:
            raise ValueError('truncate must be a positive integer')
        if len(slug) > truncate:
            # Split into words by separator, add until limit reached
            parts = slug.split(separator)
            acc = []
            total = 0
            for part in parts:
                part_len = len(part)
                if not acc:
                    next_len = part_len
                else:
                    next_len = total + len(separator) + part_len
                if next_len > truncate:
                    break
                acc.append(part)
                total = next_len
            slug = separator.join(acc)
            slug = slug.strip(separator)
            if not slug:
                return None

    return slug if slug else None
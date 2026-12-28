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
        truncate (Optional[int]): Max length of slug. Optional.
        ignore (Optional[Union[str, List[str]]]): Characters to preserve.

    Returns:
        Optional[str]: Slugified string or None if not possible.
    """
    if not isinstance(string, str):
        raise TypeError('Input must be a string')

    if not isinstance(separator, str) or not separator:
        raise ValueError('Separator must be a non-empty string')

    # Prepare ignore set
    if ignore is None:
        ignore_set = set()
    elif isinstance(ignore, str):
        ignore_set = set(ignore)
    elif isinstance(ignore, list):
        ignore_set = set(ignore)
    else:
        raise TypeError('ignore must be None, str, or list of str')

    # Normalize input
    normalized = unicodedata.normalize('NFKC', string)

    result_chars = []
    for char in normalized:
        if char in ignore_set:
            result_chars.append(char)
            continue

        cat = unicodedata.category(char)
        if cat.startswith('L') or cat.startswith('N'):
            # Letter or Number: keep or transliterate
            codepoint = str(ord(char))
            if codepoint in _TRANSLIT_MAP:
                translit = _TRANSLIT_MAP[codepoint]
                result_chars.append(translit)
            else:
                result_chars.append(char)
        elif cat.startswith('Z'):
            # Any Unicode space
            result_chars.append(' ')
        # else: skip punctuation, symbols, etc.

    # Join, split on whitespace, filter out empty, join with separator
    words = [
        w for w in ''.join(result_chars).split()
        if any(c.isalnum() or c in ignore_set for c in w)
    ]
    if not words:
        return None

    slug = separator.join(words)
    if lowercase:
        slug = slug.lower()

    # Remove any character not alphanumeric, separator, or in ignore_set
    allowed = set(separator)
    allowed.update(ignore_set)
    cleaned = []
    for c in slug:
        if c.isalnum() or c in allowed:
            cleaned.append(c)
    slug = ''.join(cleaned)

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
            # Split into words by separator, add until limit
            parts = slug.split(separator)
            acc = []
            total = 0
            for part in parts:
                if not part:
                    continue
                add_len = len(part) if not acc else len(part) + len(separator)
                if total + add_len > truncate:
                    break
                acc.append(part)
                total += add_len
            slug = separator.join(acc)
            if not slug:
                return None

    return slug if slug else None
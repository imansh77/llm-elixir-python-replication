import json
import os
import unicodedata
from typing import Optional, Any, Dict, List, Set, Union

# Load transliteration map once at module load
def _load_transliteration_map() -> Dict[str, str]:
    path = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    with open(path, encoding='utf-8') as f:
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
        truncate (int, optional): Max length of slug. Optional.
        ignore (str or list of str, optional): Characters to preserve.

    Returns:
        str or None: Slugified string or None if no valid slug.
    """
    if not isinstance(string, str):
        raise TypeError('Input must be a string')

    if not isinstance(separator, str) or not separator:
        raise ValueError('Separator must be a non-empty string')

    if ignore is None:
        ignore_set: Set[str] = set()
    elif isinstance(ignore, str):
        ignore_set = {ignore}
    elif isinstance(ignore, list):
        ignore_set = set(ignore)
    else:
        raise TypeError('ignore must be None, str, or list of str')

    # Normalize input
    normalized = unicodedata.normalize('NFKC', string)

    result_chars: List[str] = []
    for char in normalized:
        if char in ignore_set:
            result_chars.append(char)
            continue

        codepoint = ord(char)
        if char.isalnum():
            result_chars.append(char)
        elif str(codepoint) in _TRANSLIT_MAP:
            translit = _TRANSLIT_MAP[str(codepoint)]
            result_chars.append(translit)
        # else: skip punctuation/whitespace for now

    # Join, then split into words (alphanum + ignore only)
    # Replace all non-alphanum and not in ignore_set with space
    cleaned_chars: List[str] = []
    for char in ''.join(result_chars):
        if char in ignore_set:
            cleaned_chars.append(char)
        elif char.isalnum():
            cleaned_chars.append(char)
        else:
            cleaned_chars.append(' ')

    cleaned = ''.join(cleaned_chars)
    # Split on whitespace, remove empty
    words = [w for w in cleaned.split() if w]

    if not words:
        return None

    # Truncate logic: build slug word by word, not breaking words
    if truncate is not None:
        if not isinstance(truncate, int) or truncate < 1:
            raise ValueError('truncate must be a positive integer')
        acc = []
        total = 0
        for word in words:
            add_len = len(separator) if acc else 0
            if total + add_len + len(word) > truncate:
                break
            if acc:
                acc.append(separator)
                total += len(separator)
            acc.append(word)
            total += len(word)
        words = [''.join(acc).replace(separator, ' ')] if acc else []

    # Re-split in case of truncate logic
    slug = separator.join(
        w for w in ''.join(words).split() if w
    )

    if lowercase:
        slug = slug.lower()

    # Remove leading/trailing separators and collapse repeats
    while slug.startswith(separator):
        slug = slug[len(separator):]
    while slug.endswith(separator):
        slug = slug[:-len(separator)]
    while separator * 2 in slug:
        slug = slug.replace(separator * 2, separator)

    # Remove separator-only or empty slugs
    if not slug or all(c == separator for c in slug):
        return None

    return slug
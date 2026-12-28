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
        if cat.startswith('M'):  # Mark (combining), skip unless ignored
            continue
        codepoint = ord(char)
        if char.isalnum():
            result_chars.append(char)
        elif str(codepoint) in _TRANSLIT_MAP:
            translit = _TRANSLIT_MAP[str(codepoint)]
            result_chars.append(translit)
        # else: skip punctuation/space, will handle below

    # Join, then split into words (alphanum + ignore only)
    temp = ''.join(result_chars)
    words = []
    word = []
    for char in temp:
        if char in ignore_set:
            word.append(char)
        elif char.isalnum():
            word.append(char)
        else:
            if word:
                words.append(''.join(word))
                word = []
    if word:
        words.append(''.join(word))

    # Remove empty words and join with separator
    slug = separator.join(filter(None, words))
    if lowercase:
        slug = slug.lower()

    # Remove any leading/trailing/repeated separators
    while separator * 2 in slug:
        slug = slug.replace(separator * 2, separator)
    slug = slug.strip(separator)

    if not slug:
        return None

    # Truncate without breaking words
    if truncate is not None:
        if not isinstance(truncate, int) or truncate < 1:
            raise ValueError('truncate must be a positive integer')
        if len(slug) > truncate:
            # Try to fit as many whole words as possible
            split_words = slug.split(separator)
            acc = []
            total = 0
            for w in split_words:
                add_len = len(w) if not acc else len(separator) + len(w)
                if total + add_len > truncate:
                    break
                acc.append(w)
                total += add_len
            slug = separator.join(acc)
            slug = slug.strip(separator)
            if not slug:
                return None

    return slug if slug else None
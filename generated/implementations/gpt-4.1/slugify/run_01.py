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
        truncate (int, optional): Max length of slug, truncating at word boundaries.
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

    # Join and split into words
    cleaned = ''.join(result_chars)
    # Remove combining marks (accents) unless in ignore
    cleaned = ''.join(
        c for c in unicodedata.normalize('NFKD', cleaned)
        if (unicodedata.category(c) != 'Mn' or c in ignore_set)
    )
    # Split on whitespace
    words = [w for w in cleaned.strip().split() if w]

    # Remove non-alphanumeric/ignored chars from words
    def clean_word(word: str) -> str:
        return ''.join(
            c for c in word
            if c.isalnum() or c in ignore_set
        )

    cleaned_words = [clean_word(w) for w in words]
    # Remove empty words
    cleaned_words = [w for w in cleaned_words if w]

    if not cleaned_words:
        return None

    # Truncate if needed (without breaking words)
    if truncate is not None:
        if not isinstance(truncate, int) or truncate < 1:
            raise ValueError('truncate must be a positive integer')
        acc = []
        total = 0
        for i, word in enumerate(cleaned_words):
            sep_len = len(separator) if acc else 0
            next_len = total + sep_len + len(word)
            if next_len > truncate:
                break
            acc.append(word)
            total = next_len
        cleaned_words = acc
        if not cleaned_words:
            return None

    slug = separator.join(cleaned_words)
    if lowercase:
        slug = slug.lower()

    # Remove leading/trailing separators (if any)
    slug = slug.strip(separator)
    return slug or None
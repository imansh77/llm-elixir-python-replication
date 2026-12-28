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
        str or None: Slugified string or None if no valid slug can be generated.
    """
    if not isinstance(string, str):
        raise TypeError('Input must be a string.')

    if not isinstance(separator, str) or not separator:
        raise ValueError('Separator must be a non-empty string.')

    # Prepare ignore set
    if ignore is None:
        ignore_set = set()
    elif isinstance(ignore, str):
        ignore_set = set(ignore)
    elif isinstance(ignore, list):
        ignore_set = set(ignore)
    else:
        raise TypeError('ignore must be None, str, or list of str.')

    # Normalize input
    normalized = unicodedata.normalize('NFKC', string)

    result_chars = []
    for char in normalized:
        if char in ignore_set:
            result_chars.append(char)
            continue

        cat = unicodedata.category(char)
        if cat.startswith('L') or cat.startswith('N'):
            # Letter or Number: keep as is or transliterate
            codepoint = str(ord(char))
            if codepoint in _TRANSLIT_MAP:
                translit = _TRANSLIT_MAP[codepoint]
                result_chars.append(translit)
            else:
                # Remove diacritics for Latin letters
                decomp = unicodedata.normalize('NFKD', char)
                base = ''.join(c for c in decomp if not unicodedata.combining(c))
                if base and all(unicodedata.category(c).startswith(('L', 'N')) for c in base):
                    result_chars.append(base)
                else:
                    # If not a valid base, skip
                    continue
        elif cat.startswith('Z'):
            # Any kind of whitespace
            result_chars.append(' ')
        # else: skip punctuation, symbols, etc.

    # Join and split into words
    cleaned = ''.join(result_chars)
    words = [w for w in cleaned.strip().split() if w]

    if not words:
        return None

    # Lowercase if needed
    if lowercase:
        words = [w.lower() for w in words]

    # Remove separator from words (to avoid double separators)
    words = [w.replace(separator, '') for w in words]

    # Re-join with separator
    slug = separator.join(words)

    # Truncate if needed, without breaking words
    if truncate is not None:
        if not isinstance(truncate, int) or truncate < 1:
            raise ValueError('truncate must be a positive integer.')
        if len(slug) > truncate:
            # Try to fit as many whole words as possible
            acc = []
            total = 0
            for w in words:
                part = w if not acc else separator + w
                if total + len(part) > truncate:
                    break
                acc.append(w)
                total += len(part)
            slug = separator.join(acc)
            if not slug:
                return None

    # Remove leading/trailing separators (if any)
    slug = slug.strip(separator)

    return slug if slug else None
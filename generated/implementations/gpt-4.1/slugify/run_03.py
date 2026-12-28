import json
import os
import unicodedata
from typing import Optional, Dict, Any, List, Set, Union

# Load transliteration map once at module load
def _load_transliteration_map() -> Dict[str, str]:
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
        separator (str): Separator for words. Default '-'.
        lowercase (bool): Convert result to lowercase. Default True.
        truncate (int, optional): Max length of slug. Optional.
        ignore (str or list of str, optional): Characters to preserve.

    Returns:
        str or None: Slugified string or None if no valid slug.
    """
    if not isinstance(string, str):
        raise TypeError('Input must be a string')

    # Normalize ignore set
    if ignore is None:
        ignore_set: Set[str] = set()
    elif isinstance(ignore, str):
        ignore_set = set(ignore)
    else:
        ignore_set = set(ignore)

    # Normalize input
    normalized = unicodedata.normalize('NFKC', string)

    result_chars: List[str] = []
    for char in normalized:
        if char in ignore_set:
            result_chars.append(char)
            continue

        codepoint = ord(char)
        codepoint_str = str(codepoint)
        if codepoint_str in _TRANSLIT_MAP:
            translit = _TRANSLIT_MAP[codepoint_str]
            result_chars.append(translit)
            continue

        cat = unicodedata.category(char)
        if cat.startswith('L') or cat.startswith('N'):
            # Letter or Number
            result_chars.append(char)
        elif cat == 'Zs':
            # Space separator
            result_chars.append(' ')
        # else: skip punctuation, symbols, etc.

    # Join and split into words
    cleaned = ''.join(result_chars)
    words = cleaned.split()
    if not words:
        return None

    # Remove punctuation from words unless in ignore_set
    def clean_word(word: str) -> str:
        return ''.join(
            c for c in word
            if (
                c in ignore_set or
                unicodedata.category(c).startswith(('L', 'N'))
            )
        )

    cleaned_words = [clean_word(word) for word in words]
    cleaned_words = [w for w in cleaned_words if w]

    if not cleaned_words:
        return None

    # Apply separator
    slug = separator.join(cleaned_words)

    # Lowercase if needed
    if lowercase:
        slug = slug.lower()

    # Truncate if needed (without breaking words)
    if truncate is not None and truncate > 0:
        if len(slug) > truncate:
            # Try to fit as many whole words as possible
            parts = slug.split(separator)
            acc = []
            total = 0
            for part in parts:
                part_len = len(part)
                sep_len = len(separator) if acc else 0
                if total + sep_len + part_len > truncate:
                    break
                if acc:
                    total += sep_len
                acc.append(part)
                total += part_len
            slug = separator.join(acc)
        if not slug:
            return None

    # Remove leading/trailing separators (if any)
    slug = slug.strip(separator)
    return slug or None
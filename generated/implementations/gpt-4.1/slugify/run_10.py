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
        ignore_set = set()
    elif isinstance(ignore, str):
        ignore_set = {ignore}
    elif isinstance(ignore, list):
        ignore_set = set(ignore)
    else:
        raise TypeError('ignore must be None, str, or list of str')

    # Normalize input for consistent Unicode handling
    normalized = unicodedata.normalize('NFKC', string)

    result_chars = []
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
        # else: skip punctuation/whitespace for now (will handle spaces below)
        elif char.isspace():
            result_chars.append(' ')
        # else: skip (punctuation, symbols, etc.)

    # Join and split on whitespace to get words
    joined = ''.join(result_chars)
    words = [w for w in joined.split() if w]

    if not words:
        return None

    # Remove non-alphanum/ignored chars from words
    def clean_word(word: str) -> str:
        cleaned = []
        for c in word:
            if c in ignore_set:
                cleaned.append(c)
            elif c.isalnum():
                cleaned.append(c)
        return ''.join(cleaned)

    cleaned_words = [clean_word(w) for w in words]
    cleaned_words = [w for w in cleaned_words if w]

    if not cleaned_words:
        return None

    # Apply lowercase if needed
    if lowercase:
        cleaned_words = [w.lower() for w in cleaned_words]

    # Join with separator
    slug = separator.join(cleaned_words)

    # Truncate if needed, without breaking words
    if truncate is not None:
        if not isinstance(truncate, int) or truncate < 1:
            raise ValueError('truncate must be a positive integer')
        if len(slug) > truncate:
            # Try to fit as many words as possible
            acc = []
            total = 0
            for i, word in enumerate(cleaned_words):
                word_len = len(word)
                sep_len = len(separator) if acc else 0
                if total + sep_len + word_len > truncate:
                    break
                if acc:
                    total += sep_len
                acc.append(word)
                total += word_len
            slug = separator.join(acc)
            if not slug:
                return None

    # Remove leading/trailing separators (shouldn't be present, but for safety)
    slug = slug.strip(separator)

    return slug if slug else None
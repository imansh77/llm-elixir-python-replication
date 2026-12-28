"""Module for converting strings into URL-friendly slugs."""

import json
import os
import re
import unicodedata
from functools import lru_cache


@lru_cache(maxsize=1)
def _load_transliteration_map() -> dict[str, str]:
    """Loads the Unicode-to-ASCII transliteration lookup table.

    Returns:
        A dictionary mapping decimal Unicode codepoints (as strings)
        to their transliterated string equivalents.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'slugify_data.json')
    try:
        with open(data_path, encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _normalize_ignore(ignore: str | list[str] | None) -> set[str]:
    """Normalizes the `ignore` parameter into a set of characters.

    Args:
        ignore: A string or list of strings representing characters to
            preserve in the slug.

    Returns:
        A set of individual characters to ignore during cleanup.
    """
    if ignore is None:
        return set()
    if isinstance(ignore, str):
        return set(ignore)
    if isinstance(ignore, list):
        chars: set[str] = set()
        for item in ignore:
            chars.update(item)
        return chars
    raise TypeError('ignore must be a string or list of strings')


def _transliterate_char(char: str, translit_map: dict[str, str]) -> str:
    """Transliterates a single character to its ASCII equivalent.

    Args:
        char: A single character to transliterate.
        translit_map: The lookup dictionary of codepoints to replacements.

    Returns:
        The transliterated string for the given character, or the
        original character if no transliteration is found and it is
        already ASCII-safe, or an empty string if it cannot be
        represented.
    """
    codepoint = str(ord(char))
    if codepoint in translit_map:
        return translit_map[codepoint]

    if ord(char) < 128:
        return char

    normalized = unicodedata.normalize('NFKD', char)
    ascii_fallback = normalized.encode('ascii', 'ignore').decode('ascii')
    return ascii_fallback


def slugify(
    string: str,
    separator: str = '-',
    lowercase: bool = True,
    truncate: int | None = None,
    ignore: str | list[str] | None = None,
) -> str | None:
    """Converts a string into a URL-friendly slug.

    Args:
        string: The input text to transform.
        separator: Character(s) used to replace spaces between words.
            Defaults to "-".
        lowercase: Whether to convert the result to lowercase. Defaults
            to True.
        truncate: Maximum length of the slug, truncating without breaking
            words. Optional.
        ignore: Characters to preserve in the slug and skip during
            cleanup. Optional.

    Returns:
        The slugified string, or None if no valid slug can be generated.

    Raises:
        TypeError: If `string` is not a str, or if `ignore` is not a
            valid type.
        ValueError: If `truncate` is negative.
    """
    if not isinstance(string, str):
        raise TypeError('string must be a str')
    if truncate is not None and truncate < 0:
        raise ValueError('truncate must be non-negative')

    ignore_chars = _normalize_ignore(ignore)
    translit_map = _load_transliteration_map()

    transliterated_parts: list[str] = []
    for char in string:
        if char in ignore_chars:
            transliterated_parts.append(char)
        else:
            transliterated_parts.append(_transliterate_char(char, translit_map))
    transliterated = ''.join(transliterated_parts)

    if lowercase:
        preserved_positions = {
            i: c for i, c in enumerate(transliterated) if c in ignore_chars
        }
        lowered_chars = list(transliterated.lower())
        for pos, original_char in preserved_positions.items():
            lowered_chars[pos] = original_char
        transliterated = ''.join(lowered_chars)

    ignore_pattern = ''.join(re.escape(c) for c in ignore_chars)
    if ignore_pattern:
        allowed_pattern = rf'[^a-zA-Z0-9\s{ignore_pattern}]'
    else:
        allowed_pattern = r'[^a-zA-Z0-9\s]'
    cleaned = re.sub(allowed_pattern, ' ', transliterated)

    words = cleaned.split()
    if not words:
        return None

    if truncate is not None:
        truncated_words: list[str] = []
        current_length = 0
        for word in words:
            candidate_length = (
                current_length + len(word)
                if not truncated_words
                else current_length + len(separator) + len(word)
            )
            if candidate_length > truncate:
                break
            truncated_words.append(word)
            current_length = candidate_length
        words = truncated_words

    if not words:
        return None

    slug = separator.join(words)
    return slug if slug else None


if __name__ == '__main__':
    print(slugify('Hello, World!'))
    print(slugify("Madam, I'm Adam", separator=''))
    print(slugify('StUdLy CaPs', lowercase=False))
    print(slugify('Call me maybe', truncate=10))
    print(slugify('你好，世界', ignore=['你', '好']))
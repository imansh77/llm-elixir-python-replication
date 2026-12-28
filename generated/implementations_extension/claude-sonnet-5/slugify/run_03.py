"""Module for converting strings into URL-friendly slugs."""

import json
import os
import re
import unicodedata
from functools import lru_cache


@lru_cache(maxsize=1)
def _load_transliteration_data() -> dict[str, str]:
    """Loads the transliteration lookup table from slugify_data.json.

    Returns:
        A dict mapping decimal Unicode codepoints (as strings) to their
        transliterated string equivalents.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'slugify_data.json')
    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _transliterate(char: str, lookup: dict[str, str]) -> str:
    """Transliterates a single character using the lookup table.

    Falls back to Unicode NFKD normalization and ASCII encoding if the
    character is not found in the lookup table.

    Args:
        char: The character to transliterate.
        lookup: The transliteration lookup table.

    Returns:
        The transliterated string for the given character.
    """
    codepoint = str(ord(char))
    if codepoint in lookup:
        return lookup[codepoint]

    normalized = unicodedata.normalize('NFKD', char)
    ascii_bytes = normalized.encode('ascii', 'ignore')
    return ascii_bytes.decode('ascii')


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
        lowercase: Whether to convert the result to lowercase.
        truncate: Maximum length of the slug, truncating without breaking
            words.
        ignore: Characters to preserve in the slug and skip during cleanup.

    Returns:
        A slugified string containing only alphanumerics and the configured
        separator, or None if no valid slug can be generated.

    Raises:
        TypeError: If string is not a str.
    """
    if not isinstance(string, str):
        raise TypeError('string must be of type str')

    if ignore is None:
        ignore_chars: set[str] = set()
    elif isinstance(ignore, str):
        ignore_chars = set(ignore)
    else:
        ignore_chars = set(''.join(ignore))

    lookup = _load_transliteration_data()

    transliterated_chars = []
    for char in string:
        if char in ignore_chars:
            transliterated_chars.append(char)
        else:
            transliterated_chars.append(_transliterate(char, lookup))
    transliterated = ''.join(transliterated_chars)

    if lowercase:
        transliterated = ''.join(
            char if char in ignore_chars else char.lower()
            for char in transliterated
        )

    ignore_pattern = ''.join(re.escape(c) for c in ignore_chars)
    if ignore_pattern:
        cleanup_pattern = re.compile(rf'[^a-zA-Z0-9{ignore_pattern}\s]+')
    else:
        cleanup_pattern = re.compile(r'[^a-zA-Z0-9\s]+')
    cleaned = cleanup_pattern.sub(' ', transliterated)

    words = cleaned.split()

    if not words:
        return None

    if truncate is not None:
        truncated_words = []
        current_length = 0
        for word in words:
            addition_length = len(word) if not truncated_words else (
                len(word) + len(separator)
            )
            if current_length + addition_length > truncate:
                break
            truncated_words.append(word)
            current_length += addition_length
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
    print(slugify('  foo   bar  '))
    print(slugify('!!!'))
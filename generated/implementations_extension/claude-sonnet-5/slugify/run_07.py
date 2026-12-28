"""Module for converting strings into URL-friendly slugs."""

import json
import os
import re
import unicodedata
from functools import lru_cache


@lru_cache(maxsize=1)
def _load_transliteration_map() -> dict:
    """Loads the Unicode-to-ASCII transliteration lookup table.

    Returns:
        A dictionary mapping integer codepoints to their transliterated
        string equivalents. Returns an empty dict if the file is missing
        or invalid.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'slugify_data.json')
    try:
        with open(data_path, 'r', encoding='utf-8') as file_obj:
            raw_map = json.load(file_obj)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return {}

    return {int(codepoint): value for codepoint, value in raw_map.items()}


def _transliterate(char: str, translit_map: dict) -> str:
    """Transliterates a single character using the lookup map.

    Falls back to Unicode NFKD decomposition and ASCII encoding if the
    character is not present in the lookup map.

    Args:
        char: A single character to transliterate.
        translit_map: Mapping of codepoints to transliterated strings.

    Returns:
        The transliterated representation of the character.
    """
    codepoint = ord(char)
    if codepoint in translit_map:
        return translit_map[codepoint]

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
        TypeError: If `string` is not a str.
    """
    if not isinstance(string, str):
        raise TypeError('string must be of type str')

    if truncate is not None and (not isinstance(truncate, int) or truncate < 0):
        raise ValueError('truncate must be a non-negative integer')

    if isinstance(ignore, str):
        ignore_chars = set(ignore)
    elif ignore is not None:
        ignore_chars = set(''.join(ignore))
    else:
        ignore_chars = set()

    translit_map = _load_transliteration_map()

    transliterated_parts = []
    for char in string:
        if char in ignore_chars:
            transliterated_parts.append(char)
        elif char.isalnum() and ord(char) < 128:
            transliterated_parts.append(char)
        elif char.isspace():
            transliterated_parts.append(' ')
        else:
            transliterated_parts.append(_transliterate(char, translit_map))

    transliterated = ''.join(transliterated_parts)

    ignore_pattern = ''.join(re.escape(char) for char in ignore_chars)
    allowed_pattern = f'[^a-zA-Z0-9\\s{ignore_pattern}]' if ignore_pattern else r'[^a-zA-Z0-9\s]'
    cleaned = re.sub(allowed_pattern, ' ', transliterated)

    words = cleaned.split()
    if not words:
        return None

    if lowercase:
        words = [
            ''.join(
                char.lower() if char not in ignore_chars else char
                for char in word
            )
            for word in words
        ]

    if truncate is not None:
        result_words = []
        current_length = 0
        for word in words:
            projected_length = current_length + len(word)
            if result_words:
                projected_length += len(separator)

            if projected_length > truncate:
                break

            result_words.append(word)
            current_length = projected_length

        words = result_words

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
"""Module for converting strings into URL-friendly slugs."""

import json
import os
import re
import unicodedata


def _load_transliteration_map() -> dict:
    """Load the Unicode-to-ASCII transliteration lookup table.

    Returns:
        A dict mapping integer codepoints to their transliteration strings.
        Returns an empty dict if the data file is missing or invalid.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'slugify_data.json')
    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            raw_map = json.load(f)
        return {int(codepoint): value for codepoint, value in raw_map.items()}
    except (FileNotFoundError, json.JSONDecodeError, ValueError):
        return {}


_TRANSLITERATION_MAP = _load_transliteration_map()


def _transliterate_char(char: str, ignore_set: set) -> str:
    """Transliterate a single character using the lookup map.

    Args:
        char: The character to transliterate.
        ignore_set: Characters to preserve unchanged.

    Returns:
        The transliterated (or original) character/string.
    """
    if char in ignore_set:
        return char

    codepoint = ord(char)
    if codepoint in _TRANSLITERATION_MAP:
        return _TRANSLITERATION_MAP[codepoint]

    if codepoint < 128:
        return char

    normalized = unicodedata.normalize('NFKD', char)
    ascii_equivalent = normalized.encode('ascii', 'ignore').decode('ascii')
    return ascii_equivalent


def slugify(
    string: str,
    separator: str = '-',
    lowercase: bool = True,
    truncate: int = None,
    ignore=None,
) -> str | None:
    """Convert a string into a URL-friendly slug.

    Args:
        string: The input text to transform.
        separator: Character(s) used to replace spaces between words.
        lowercase: Whether to convert the result to lowercase.
        truncate: Maximum length of the slug, truncating without breaking
            words.
        ignore: Character(s) to preserve in the slug and skip during
            cleanup. Can be a string or a list of strings.

    Returns:
        A slugified string, or None if no valid slug can be generated.

    Raises:
        TypeError: If string is not a str, or if options have invalid types.
    """
    if not isinstance(string, str):
        raise TypeError('string must be of type str')
    if not isinstance(separator, str):
        raise TypeError('separator must be of type str')
    if not isinstance(lowercase, bool):
        raise TypeError('lowercase must be of type bool')
    if truncate is not None and not isinstance(truncate, int):
        raise TypeError('truncate must be of type int')

    if ignore is None:
        ignore_set = set()
    elif isinstance(ignore, str):
        ignore_set = set(ignore)
    elif isinstance(ignore, list):
        ignore_set = set()
        for item in ignore:
            if not isinstance(item, str):
                raise TypeError('ignore list items must be of type str')
            ignore_set.update(item)
    else:
        raise TypeError('ignore must be of type str or list of str')

    if not string:
        return None

    transliterated_parts = [
        _transliterate_char(char, ignore_set) for char in string
    ]
    transliterated = ''.join(transliterated_parts)

    if lowercase:
        preserved_chars = {char: char for char in ignore_set}
        result_chars = []
        for char in transliterated:
            if char in preserved_chars:
                result_chars.append(char)
            else:
                result_chars.append(char.lower())
        transliterated = ''.join(result_chars)

    escaped_ignore = ''.join(re.escape(char) for char in ignore_set)
    if escaped_ignore:
        keep_pattern = f'[^a-zA-Z0-9\\s{escaped_ignore}]'
    else:
        keep_pattern = r'[^a-zA-Z0-9\s]'

    cleaned = re.sub(keep_pattern, ' ', transliterated)
    words = cleaned.split()

    if not words:
        return None

    if truncate is not None and truncate > 0:
        selected_words = []
        current_length = 0
        for word in words:
            additional_length = len(word) if not selected_words else len(word) + len(separator)
            if current_length + additional_length <= truncate:
                selected_words.append(word)
                current_length += additional_length
            else:
                break
        words = selected_words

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
    print(slugify(''))
    print(slugify('!!!'))
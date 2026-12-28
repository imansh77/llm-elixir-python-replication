"""Module for converting strings into URL-friendly slugs."""

import json
import os
import re
import unicodedata
from typing import Optional, Union


def _load_transliteration_data() -> dict[str, str]:
    """Load the Unicode-to-ASCII transliteration lookup table.

    Returns:
        A dict mapping decimal Unicode codepoints (as strings) to their
        transliterated string equivalents. Returns an empty dict if the
        data file cannot be found or parsed.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'slugify_data.json')
    try:
        with open(data_path, encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


_TRANSLITERATION_MAP = _load_transliteration_data()


def _normalize_ignore(ignore: Optional[Union[str, list[str]]]) -> set[str]:
    """Normalize the `ignore` option into a set of individual characters."""
    if ignore is None:
        return set()
    if isinstance(ignore, str):
        return set(ignore)
    if isinstance(ignore, list):
        chars: set[str] = set()
        for item in ignore:
            if not isinstance(item, str):
                raise TypeError('ignore list items must be strings')
            chars.update(item)
        return chars
    raise TypeError('ignore must be a string or a list of strings')


def _transliterate_char(char: str, ignore_chars: set[str]) -> str:
    """Transliterate a single character to its ASCII equivalent.

    If the character is in `ignore_chars`, it is returned unchanged.
    Otherwise, it is looked up in the transliteration map by codepoint;
    if not found, Unicode NFKD normalization is attempted to strip
    diacritics, falling back to an empty string for unrepresentable
    characters.
    """
    if char in ignore_chars:
        return char

    codepoint = str(ord(char))
    if codepoint in _TRANSLITERATION_MAP:
        return _TRANSLITERATION_MAP[codepoint]

    normalized = unicodedata.normalize('NFKD', char)
    ascii_bytes = normalized.encode('ascii', 'ignore')
    return ascii_bytes.decode('ascii')


def slugify(
    string: str,
    separator: str = '-',
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, list[str]]] = None,
) -> Optional[str]:
    """Convert a string into a URL-friendly slug.

    Args:
        string: The input text to transform.
        separator: Character(s) used to replace spaces between words.
        lowercase: Whether to convert the result to lowercase.
        truncate: Maximum length of the slug; truncation avoids breaking
            words.
        ignore: Character(s) to preserve unchanged in the slug.

    Returns:
        The slugified string, or None if no valid slug can be generated.

    Raises:
        TypeError: If `string` is not a str, or if `ignore` is not a
            string or list of strings.
        ValueError: If `truncate` is negative.
    """
    if not isinstance(string, str):
        raise TypeError('string must be a str')
    if truncate is not None and truncate < 0:
        raise ValueError('truncate must be non-negative')

    ignore_chars = _normalize_ignore(ignore)

    transliterated = ''.join(
        _transliterate_char(char, ignore_chars) for char in string
    )

    result_chars: list[str] = []
    for char in transliterated:
        if char in ignore_chars:
            result_chars.append(char)
        elif char.isalnum() and char.isascii():
            result_chars.append(char)
        elif char.isspace() or not char.isalnum():
            result_chars.append(' ')
        else:
            result_chars.append(' ')
    cleaned = ''.join(result_chars)

    ignore_pattern = ''.join(re.escape(c) for c in ignore_chars)
    if ignore_pattern:
        split_pattern = f'[^a-zA-Z0-9{ignore_pattern}]+'
    else:
        split_pattern = r'[^a-zA-Z0-9]+'

    words = [w for w in re.split(split_pattern, cleaned) if w]

    if not words:
        return None

    if truncate is not None:
        truncated_words: list[str] = []
        current_length = 0
        for word in words:
            addition = len(word) if not truncated_words else len(word) + len(separator)
            if current_length + addition > truncate:
                break
            truncated_words.append(word)
            current_length += addition
        words = truncated_words

    if not words:
        return None

    slug = separator.join(words)

    if lowercase:
        slug = slug.lower()

    return slug if slug else None


if __name__ == '__main__':
    print(slugify('Hello, World!'))
    print(slugify("Madam, I'm Adam", separator=''))
    print(slugify('StUdLy CaPs', lowercase=False))
    print(slugify('Call me maybe', truncate=10))
    print(slugify('你好，世界', ignore=['你', '好']))
    print(slugify('  foo   bar  '))
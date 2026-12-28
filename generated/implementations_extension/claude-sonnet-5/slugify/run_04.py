"""Module for converting strings into URL-friendly slugs."""

import json
import os
import re
import unicodedata


def _load_transliteration_map() -> dict[str, str]:
    """Load the Unicode-to-ASCII transliteration lookup table.

    Returns:
        A dictionary mapping decimal Unicode codepoints (as strings) to
        their transliterated string equivalents. Returns an empty dict
        if the data file cannot be found or parsed.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'slugify_data.json')
    try:
        with open(data_path, encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


_TRANSLITERATION_MAP = _load_transliteration_map()


def _normalize_ignore(ignore: str | list[str] | None) -> list[str]:
    """Normalize the `ignore` option into a list of single characters.

    Args:
        ignore: A string or list of strings representing characters to
            preserve during slugification.

    Returns:
        A list of individual characters to ignore/preserve.
    """
    if ignore is None:
        return []
    if isinstance(ignore, str):
        return list(ignore)
    if isinstance(ignore, list):
        chars = []
        for item in ignore:
            chars.extend(list(item))
        return chars
    raise TypeError('ignore must be a str, list of str, or None')


def _transliterate_char(char: str, ignore_chars: list[str]) -> str:
    """Transliterate a single character using the lookup map.

    Args:
        char: The character to transliterate.
        ignore_chars: Characters to preserve unchanged.

    Returns:
        The transliterated representation of the character, or the
        original character if it's in the ignore list, or an empty
        string if it has no valid mapping and isn't alphanumeric/space.
    """
    if char in ignore_chars:
        return char

    codepoint = str(ord(char))
    if codepoint in _TRANSLITERATION_MAP:
        return _TRANSLITERATION_MAP[codepoint]

    if char.isalnum() and ord(char) < 128:
        return char

    if char.isspace():
        return ' '

    normalized = unicodedata.normalize('NFKD', char)
    ascii_char = normalized.encode('ascii', 'ignore').decode('ascii')
    if ascii_char:
        return ascii_char

    return ''


def _truncate_without_breaking_words(text: str, max_length: int,
                                      separator: str) -> str:
    """Truncate slug text to a maximum length without breaking words.

    Args:
        text: The slug text (words already joined by separator).
        max_length: Maximum allowed length of the result.
        separator: The separator string used between words.

    Returns:
        A truncated version of the text that does not exceed max_length
        and does not cut a word in half. May return an empty string if
        no word fits within the limit.
    """
    if len(text) <= max_length:
        return text

    if not separator:
        return text[:max_length]

    words = text.split(separator)
    result_words: list[str] = []
    current_length = 0

    for word in words:
        addition = word if not result_words else separator + word
        if current_length + len(addition) > max_length:
            break
        result_words.append(word)
        current_length += len(addition)

    return separator.join(result_words)


def slugify(
    string: str,
    *,
    separator: str = '-',
    lowercase: bool = True,
    truncate: int | None = None,
    ignore: str | list[str] | None = None,
) -> str | None:
    """Convert a string into a URL-friendly slug.

    Transliterates Unicode characters into alphanumeric equivalents,
    replaces whitespace and punctuation with a separator, and applies
    optional casing and truncation rules.

    Args:
        string: The input text to slugify.
        separator: Character(s) used to join words. Defaults to "-".
        lowercase: Whether to lowercase the result. Defaults to True.
        truncate: Maximum length of the resulting slug, truncating
            without breaking words. Optional.
        ignore: Character(s) to preserve unchanged in the output.
            Optional.

    Returns:
        The slugified string, or None if no valid slug could be
        generated (e.g., the input is empty or contains only invalid
        characters).

    Raises:
        TypeError: If `string` is not a str, or `ignore` is an invalid
            type.
        ValueError: If `truncate` is negative.
    """
    if not isinstance(string, str):
        raise TypeError('string must be of type str')

    if truncate is not None and truncate < 0:
        raise ValueError('truncate must be a non-negative integer')

    ignore_chars = _normalize_ignore(ignore)

    transliterated_parts = [
        _transliterate_char(char, ignore_chars) for char in string
    ]
    transliterated = ''.join(transliterated_parts)

    ignore_pattern = ''.join(re.escape(c) for c in ignore_chars)
    if ignore_pattern:
        allowed_pattern = rf'[^a-zA-Z0-9\s{ignore_pattern}]'
    else:
        allowed_pattern = r'[^a-zA-Z0-9\s]'

    cleaned = re.sub(allowed_pattern, ' ', transliterated)

    if ignore_chars:
        split_pattern = f"[\\s{ignore_pattern}]+|(?<=[{ignore_pattern}])|(?=[{ignore_pattern}])"
        raw_tokens = re.split(split_pattern, cleaned)
        words = [token for token in raw_tokens if token]
    else:
        words = cleaned.split()

    if not words:
        return None

    slug = separator.join(words)

    if lowercase:
        slug = slug.lower()

    if truncate is not None:
        slug = _truncate_without_breaking_words(slug, truncate, separator)

    return slug if slug else None


if __name__ == '__main__':
    print(slugify('Hello, World!'))
    print(slugify("Madam, I'm Adam", separator=''))
    print(slugify('StUdLy CaPs', lowercase=False))
    print(slugify('Call me maybe', truncate=10))
    print(slugify('你好，世界', ignore=['你', '好']))
    print(slugify('  foo   bar  '))
    print(slugify('!!!'))
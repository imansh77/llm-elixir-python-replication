"""Module for converting strings into URL-friendly slugs."""

import json
import os
import re
import unicodedata
from functools import lru_cache


@lru_cache(maxsize=1)
def _load_transliteration_data() -> dict[str, str]:
    """Loads and caches the Unicode transliteration lookup table.

    Returns:
        A dict mapping decimal Unicode codepoint strings to their
        transliterated ASCII equivalents. Returns an empty dict if the
        data file cannot be found or parsed.
    """
    data_path = os.path.join(os.path.dirname(__file__), 'slugify_data.json')
    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _transliterate_char(char: str, lookup: dict[str, str]) -> str:
    """Transliterates a single character using the lookup table.

    Falls back to Unicode NFKD normalization when the character is not
    present in the lookup table.

    Args:
        char: A single character to transliterate.
        lookup: The codepoint-to-transliteration mapping.

    Returns:
        The transliterated representation of the character.
    """
    codepoint = str(ord(char))
    if codepoint in lookup:
        return lookup[codepoint]

    normalized = unicodedata.normalize('NFKD', char)
    ascii_char = normalized.encode('ascii', 'ignore').decode('ascii')
    return ascii_char if ascii_char else char


def _transliterate(text: str, ignore_chars: set[str]) -> str:
    """Transliterates a full string, preserving ignored characters.

    Args:
        text: The input string to transliterate.
        ignore_chars: A set of characters to leave untouched.

    Returns:
        The transliterated string.
    """
    lookup = _load_transliteration_data()
    result_chars = []
    for char in text:
        if char in ignore_chars:
            result_chars.append(char)
        else:
            result_chars.append(_transliterate_char(char, lookup))
    return ''.join(result_chars)


def _normalize_ignore_option(ignore: str | list[str] | None) -> set[str]:
    """Normalizes the `ignore` option into a set of individual characters.

    Args:
        ignore: A string or list of strings representing characters or
            substrings to preserve.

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
    raise TypeError("ignore must be a str, list of str, or None")


def _truncate_without_breaking_words(
    words: list[str], separator: str, truncate: int
) -> list[str]:
    """Truncates a list of words to fit within a max length.

    Words are joined by `separator`, ensuring the total length never
    exceeds `truncate`, and no word is partially included.

    Args:
        words: The list of slug word segments.
        separator: The separator used to join words.
        truncate: The maximum allowed length of the joined result.

    Returns:
        A truncated list of words, possibly empty.
    """
    result: list[str] = []
    current_length = 0
    sep_length = len(separator)

    for word in words:
        addition = len(word) if not result else sep_length + len(word)
        if current_length + addition > truncate:
            break
        result.append(word)
        current_length += addition

    return result


def slugify(
    string: str,
    separator: str = '-',
    lowercase: bool = True,
    truncate: int | None = None,
    ignore: str | list[str] | None = None,
) -> str | None:
    """Converts a string into a URL-friendly slug.

    Transliterates Unicode characters into ASCII equivalents, strips or
    replaces punctuation and whitespace, and applies optional casing,
    truncation, and character-preservation rules.

    Args:
        string: The input text to slugify.
        separator: Character(s) used to join words. Defaults to "-".
        lowercase: Whether to lowercase the result. Defaults to True.
        truncate: Maximum length of the resulting slug, without breaking
            words. Optional.
        ignore: Character(s) to preserve unchanged in the slug. Optional.

    Returns:
        The slugified string, or None if no valid slug could be produced.

    Raises:
        TypeError: If `string` is not a str, or `ignore` is an invalid type.
    """
    if not isinstance(string, str):
        raise TypeError("string must be of type str")

    ignore_chars = _normalize_ignore_option(ignore)

    transliterated = _transliterate(string, ignore_chars)

    if lowercase:
        preserved_positions = {
            i: c for i, c in enumerate(transliterated) if c in ignore_chars
        }
        transliterated = transliterated.lower()
        if preserved_positions:
            chars = list(transliterated)
            for i, c in preserved_positions.items():
                chars[i] = c
            transliterated = ''.join(chars)

    escaped_ignore = ''.join(re.escape(c) for c in ignore_chars)
    allowed_pattern = rf'[^a-zA-Z0-9\s{escaped_ignore}]'
    cleaned = re.sub(allowed_pattern, ' ', transliterated)

    words = [w for w in cleaned.split() if w]

    if not words:
        return None

    if truncate is not None:
        words = _truncate_without_breaking_words(words, separator, truncate)
        if not words:
            return None

    slug = separator.join(words)

    return slug if slug else None


if __name__ == '__main__':
    print(slugify("Hello, World!"))
    print(slugify("Madam, I'm Adam", separator=""))
    print(slugify("StUdLy CaPs", lowercase=False))
    print(slugify("Call me maybe", truncate=10))
    print(slugify("你好，世界", ignore=["你", "好"]))
    print(slugify("  foo   bar  "))
    print(slugify("!!!"))
    print(slugify(""))
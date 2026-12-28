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
        A dictionary mapping decimal Unicode codepoints (as strings) to
        their transliterated equivalents. Returns an empty dict if the
        file cannot be found or parsed.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'slugify_data.json')
    try:
        with open(data_path, 'r', encoding='utf-8') as file_handle:
            return json.load(file_handle)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _transliterate(text: str, ignore_set: set[str]) -> str:
    """Transliterates Unicode characters into ASCII equivalents.

    Args:
        text: The input string to transliterate.
        ignore_set: Characters that should be preserved as-is.

    Returns:
        A transliterated string with Unicode characters replaced by their
        ASCII equivalents, except for characters in ignore_set.
    """
    lookup_table = _load_transliteration_data()
    result_chars = []

    for char in text:
        if char in ignore_set:
            result_chars.append(char)
            continue

        codepoint = str(ord(char))
        if codepoint in lookup_table:
            result_chars.append(lookup_table[codepoint])
        else:
            result_chars.append(char)

    return ''.join(result_chars)


def _normalize_ignore_option(ignore: str | list[str] | None) -> set[str]:
    """Normalizes the ignore option into a set of characters.

    Args:
        ignore: A string or list of strings representing characters to
            preserve during slugification.

    Returns:
        A set of individual characters to ignore.
    """
    if ignore is None:
        return set()

    if isinstance(ignore, str):
        return set(ignore)

    if isinstance(ignore, list):
        chars = set()
        for item in ignore:
            chars.update(item)
        return chars

    raise TypeError(
        f"'ignore' must be a str, list of str, or None, got {type(ignore)}"
    )


def slugify(
    string: str,
    separator: str = '-',
    lowercase: bool = True,
    truncate: int | None = None,
    ignore: str | list[str] | None = None,
) -> str | None:
    """Converts a string into a URL-friendly slug.

    Transliterates Unicode characters into alphanumeric equivalents,
    removes punctuation and whitespace, and applies configurable options
    for separator, casing, truncation, and ignored characters.

    Args:
        string: The input text to transform.
        separator: Character(s) used to replace spaces between words.
        lowercase: Whether to convert the result to lowercase.
        truncate: Maximum length of the slug; truncates without breaking
            words. If None, no truncation is applied.
        ignore: Characters to preserve in the slug and skip during cleanup.

    Returns:
        A slugified string containing only alphanumerics, ignored
        characters, and the configured separator. Returns None if no
        valid slug can be generated.

    Raises:
        TypeError: If string is not a str, or if options have invalid
            types.
        ValueError: If truncate is negative.
    """
    if not isinstance(string, str):
        raise TypeError(f"'string' must be a str, got {type(string)}")

    if not isinstance(separator, str):
        raise TypeError(f"'separator' must be a str, got {type(separator)}")

    if not isinstance(lowercase, bool):
        raise TypeError(f"'lowercase' must be a bool, got {type(lowercase)}")

    if truncate is not None:
        if not isinstance(truncate, int):
            raise TypeError(
                f"'truncate' must be an int or None, got {type(truncate)}"
            )
        if truncate < 0:
            raise ValueError("'truncate' must be non-negative")

    if not string:
        return None

    ignore_set = _normalize_ignore_option(ignore)

    normalized = unicodedata.normalize('NFC', string)
    transliterated = _transliterate(normalized, ignore_set)

    if lowercase:
        preserved_positions = {
            i: char for i, char in enumerate(transliterated)
            if char in ignore_set
        }
        lowered_chars = list(transliterated.lower())
        for pos, char in preserved_positions.items():
            lowered_chars[pos] = char
        transliterated = ''.join(lowered_chars)

    escaped_ignore = ''.join(re.escape(char) for char in ignore_set)
    if escaped_ignore:
        word_pattern = f'[^a-zA-Z0-9{escaped_ignore}]+'
    else:
        word_pattern = r'[^a-zA-Z0-9]+'

    words = [word for word in re.split(word_pattern, transliterated) if word]

    if not words:
        return None

    if truncate is not None:
        selected_words = []
        current_length = 0

        for word in words:
            additional_length = len(word)
            if selected_words:
                additional_length += len(separator)

            if current_length + additional_length <= truncate:
                selected_words.append(word)
                current_length += additional_length
            else:
                break

        words = selected_words

    if not words:
        return None

    return separator.join(words)


if __name__ == '__main__':
    print(slugify("Hello, World!"))
    print(slugify("Madam, I'm Adam", separator=""))
    print(slugify("StUdLy CaPs", lowercase=False))
    print(slugify("Call me maybe", truncate=10))
    print(slugify("你好，世界", ignore=["你", "好"]))
    print(slugify("  foo   bar  "))
    print(slugify(""))
    print(slugify("!!!"))
"""Module for converting strings into URL-friendly slugs.

Provides a `slugify` function that transliterates Unicode characters,
removes punctuation, and formats strings into clean, standardized slugs.
"""

import json
import os
import re
from functools import lru_cache


@lru_cache(maxsize=1)
def _load_transliteration_map() -> dict:
    """Loads the Unicode-to-ASCII transliteration map from JSON file.

    Returns:
        A dictionary mapping integer codepoints to their string
        transliterations. Returns an empty dict if the file is missing
        or invalid.
    """
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              'slugify_data.json')
    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            raw_map = json.load(f)
    except (OSError, json.JSONDecodeError):
        return {}

    return {int(codepoint): value for codepoint, value in raw_map.items()}


def _transliterate(text: str, ignore_set: set) -> str:
    """Converts Unicode characters in text to ASCII equivalents.

    Args:
        text: The input string to transliterate.
        ignore_set: A set of characters to leave untouched.

    Returns:
        The transliterated string.
    """
    transliteration_map = _load_transliteration_map()
    result_chars = []

    for char in text:
        if char in ignore_set:
            result_chars.append(char)
            continue

        codepoint = ord(char)
        if codepoint < 128:
            result_chars.append(char)
        elif codepoint in transliteration_map:
            result_chars.append(transliteration_map[codepoint])
        else:
            result_chars.append(' ')

    return ''.join(result_chars)


def _normalize_ignore_option(ignore) -> set:
    """Normalizes the `ignore` option into a set of individual characters.

    Args:
        ignore: A string or list of strings representing characters or
            substrings to ignore.

    Returns:
        A set of individual characters to preserve during slugification.
    """
    if ignore is None:
        return set()

    if isinstance(ignore, str):
        ignore_items = [ignore]
    elif isinstance(ignore, (list, tuple)):
        ignore_items = ignore
    else:
        raise TypeError(
            "ignore must be a string or list of strings, "
            f"got {type(ignore).__name__}"
        )

    ignore_chars = set()
    for item in ignore_items:
        if not isinstance(item, str):
            raise TypeError(
                f"ignore items must be strings, got {type(item).__name__}"
            )
        ignore_chars.update(item)

    return ignore_chars


def slugify(
    string: str,
    separator: str = '-',
    lowercase: bool = True,
    truncate: int = None,
    ignore=None,
):
    """Converts a string into a URL-friendly slug.

    Transliterates Unicode characters into ASCII equivalents using a
    static lookup table, removes punctuation and extra whitespace, and
    formats the result according to the provided options.

    Args:
        string: The input text to slugify.
        separator: Character(s) used to join words. Defaults to "-".
        lowercase: Whether to lowercase the result. Defaults to True.
        truncate: Maximum length of the final slug. Truncation occurs at
            word boundaries, never splitting a word. Optional.
        ignore: A string or list of strings representing characters to
            preserve unchanged in the output, exempt from removal or
            transliteration. Optional.

    Returns:
        The generated slug as a string, or None if no valid slug could
        be produced from the input.

    Raises:
        TypeError: If `string` is not a str, or if `ignore` is not a
            string or list of strings.
        ValueError: If `truncate` is provided but is not a positive
            integer.
    """
    if not isinstance(string, str):
        raise TypeError(f"string must be a str, got {type(string).__name__}")

    if truncate is not None:
        if not isinstance(truncate, int) or isinstance(truncate, bool):
            raise ValueError("truncate must be an integer")
        if truncate <= 0:
            raise ValueError("truncate must be a positive integer")

    ignore_chars = _normalize_ignore_option(ignore)

    transliterated = _transliterate(string, ignore_chars)

    if lowercase:
        preserved_map = {}
        chars = []
        for char in transliterated:
            if char in ignore_chars:
                chars.append(char)
            else:
                chars.append(char.lower())
        transliterated = ''.join(chars)

    ignore_pattern = ''.join(re.escape(c) for c in ignore_chars)
    if ignore_pattern:
        allowed_pattern = f'[^a-zA-Z0-9{ignore_pattern}]+'
    else:
        allowed_pattern = r'[^a-zA-Z0-9]+'

    words = re.split(allowed_pattern, transliterated)
    words = [w for w in words if w]

    if not words:
        return None

    if truncate is not None:
        result_words = []
        current_length = 0
        sep_len = len(separator)

        for word in words:
            additional_length = len(word) + (sep_len if result_words else 0)
            if current_length + additional_length <= truncate:
                result_words.append(word)
                current_length += additional_length
            else:
                break

        words = result_words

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
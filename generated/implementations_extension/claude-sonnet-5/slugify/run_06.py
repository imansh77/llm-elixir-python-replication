"""Module for converting strings into URL-friendly slugs.

Provides a `slugify` function that transliterates Unicode characters into
ASCII equivalents using a static lookup table (slugify_data.json), then
cleans up punctuation and whitespace to produce a standardized slug.
"""

import json
import os
import re
import unicodedata
from functools import lru_cache


_DATA_FILENAME = 'slugify_data.json'


@lru_cache(maxsize=1)
def _load_transliteration_map() -> dict:
    """Loads the Unicode-to-ASCII transliteration map from JSON file.

    Returns:
        A dict mapping integer codepoints to their string replacements.

    Raises:
        FileNotFoundError: if the data file cannot be located.
        ValueError: if the data file contains invalid JSON.
    """
    data_path = os.path.join(os.getcwd(), _DATA_FILENAME)
    try:
        with open(data_path, encoding='utf-8') as f:
            raw_map = json.load(f)
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            f'Transliteration data file not found: {data_path}'
        ) from exc
    except json.JSONDecodeError as exc:
        raise ValueError(
            f'Invalid JSON in transliteration data file: {data_path}'
        ) from exc

    return {int(codepoint): value for codepoint, value in raw_map.items()}


def _normalize_ignore_option(ignore) -> set:
    """Normalizes the `ignore` option into a set of single characters.

    Args:
        ignore: None, a string, or a list/tuple of strings.

    Returns:
        A set of characters to preserve during slugification.

    Raises:
        TypeError: if `ignore` is not None, str, list, or tuple.
    """
    if ignore is None:
        return set()
    if isinstance(ignore, str):
        return set(ignore)
    if isinstance(ignore, (list, tuple)):
        chars = set()
        for item in ignore:
            if not isinstance(item, str):
                raise TypeError(
                    f'ignore list items must be str, got {type(item).__name__}'
                )
            chars.update(item)
        return chars
    raise TypeError(
        f'ignore must be str, list, or tuple, got {type(ignore).__name__}'
    )


def _transliterate_char(char: str, translit_map: dict, ignore_chars: set) -> str:
    """Transliterates a single character using the lookup map.

    Args:
        char: The character to transliterate.
        translit_map: Codepoint-to-replacement lookup map.
        ignore_chars: Characters to leave untouched.

    Returns:
        The transliterated (or original) character/string.
    """
    if char in ignore_chars:
        return char

    codepoint = ord(char)
    if codepoint in translit_map:
        return translit_map[codepoint]

    normalized = unicodedata.normalize('NFKD', char)
    ascii_char = normalized.encode('ascii', 'ignore').decode('ascii')
    return ascii_char if ascii_char else char


def _transliterate_string(text: str, translit_map: dict, ignore_chars: set) -> str:
    """Transliterates an entire string, character by character.

    Args:
        text: The input string.
        translit_map: Codepoint-to-replacement lookup map.
        ignore_chars: Characters to leave untouched.

    Returns:
        The fully transliterated string.
    """
    return ''.join(
        _transliterate_char(char, translit_map, ignore_chars) for char in text
    )


def slugify(
    string: str,
    separator: str = '-',
    lowercase: bool = True,
    truncate: int = None,
    ignore=None,
) -> str:
    """Converts a string into a URL-friendly slug.

    Args:
        string: The input text to transform.
        separator: Character(s) used to replace spaces between words.
            Defaults to "-".
        lowercase: Whether to convert the result to lowercase.
            Defaults to True.
        truncate: Maximum length of the slug, truncating without breaking
            words. Optional.
        ignore: Characters to preserve in the slug and skip during
            cleanup. Can be a string or a list/tuple of strings. Optional.

    Returns:
        The slugified string, or None if no valid slug can be generated.

    Raises:
        TypeError: if `string` is not a str, or if `ignore`/`truncate`
            have invalid types.
        ValueError: if `truncate` is negative.
    """
    if not isinstance(string, str):
        raise TypeError(f'string must be str, got {type(string).__name__}')
    if not isinstance(separator, str):
        raise TypeError(
            f'separator must be str, got {type(separator).__name__}'
        )
    if truncate is not None:
        if not isinstance(truncate, int):
            raise TypeError(
                f'truncate must be int, got {type(truncate).__name__}'
            )
        if truncate < 0:
            raise ValueError('truncate must be a non-negative integer')

    ignore_chars = _normalize_ignore_option(ignore)
    translit_map = _load_transliteration_map()

    transliterated = _transliterate_string(string, translit_map, ignore_chars)

    if lowercase:
        preserved_positions = {
            i: char for i, char in enumerate(transliterated) if char in ignore_chars
        }
        transliterated = transliterated.lower()
        if preserved_positions:
            chars = list(transliterated)
            for i, char in preserved_positions.items():
                chars[i] = char
            transliterated = ''.join(chars)

    ignore_pattern = ''.join(re.escape(c) for c in ignore_chars)
    if ignore_pattern:
        keep_pattern = rf'[^a-zA-Z0-9\s{ignore_pattern}]'
    else:
        keep_pattern = r'[^a-zA-Z0-9\s]'

    cleaned = re.sub(keep_pattern, ' ', transliterated)

    words = cleaned.split()
    if not words:
        return None

    if truncate is not None and truncate >= 0:
        result_words = []
        current_length = 0
        for word in words:
            candidate_length = (
                current_length + len(word)
                if not result_words
                else current_length + len(separator) + len(word)
            )
            if candidate_length > truncate:
                break
            result_words.append(word)
            current_length = candidate_length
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
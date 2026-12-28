import json
import re
import unicodedata
from typing import Optional, Union, List

def load_transliteration_data() -> dict:
    with open('slugify_data.json', 'r', encoding='utf-8') as f:
        return json.load(f)

TRANSLITERATION_DATA = load_transliteration_data()

def slugify(
    string: str,
    *,
    separator: str = '-',
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None,
) -> Optional[str]:
    if ignore is None:
        ignore = []
    elif isinstance(ignore, str):
        ignore = list(ignore)

    # Normalize and transliterate the input string
    normalized_string = unicodedata.normalize('NFD', string)
    transliterated_string = ''
    for char in normalized_string:
        codepoint = str(ord(char))
        if codepoint in TRANSLITERATION_DATA:
            transliterated_string += TRANSLITERATION_DATA[codepoint]
        else:
            transliterated_string += char

    # Remove accents and other diacritics
    transliterated_string = ''.join(
        c for c in transliterated_string
        if not unicodedata.combining(c)
    )

    # Replace ignored characters with their original form
    for char in ignore:
        transliterated_string = transliterated_string.replace(char, f'__{char}__')

    # Remove punctuation and other non-alphanumeric characters
    cleaned_string = re.sub(r'[^\w\s-]', '', transliterated_string)

    # Replace ignored characters back to their original form
    for char in ignore:
        cleaned_string = cleaned_string.replace(f'__{char}__', char)

    # Replace whitespace with the separator
    slug = re.sub(r'\s+', separator, cleaned_string.strip())

    # Remove non-alphanumeric characters except the separator and ignored characters
    slug = re.sub(
        rf'[^\w{re.escape(separator)}{re.escape("".join(ignore))}]',
        '',
        slug,
    )

    if lowercase:
        slug = slug.lower()

    # Truncate the slug if necessary
    if truncate is not None:
        words = slug.split(separator)
        truncated_slug = []
        length = 0
        for word in words:
            if length + len(word) + len(truncated_slug) * len(separator) <= truncate:
                truncated_slug.append(word)
                length += len(word)
            else:
                break
        slug = separator.join(truncated_slug)

    # Return None if the slug is empty
    return slug if slug else None
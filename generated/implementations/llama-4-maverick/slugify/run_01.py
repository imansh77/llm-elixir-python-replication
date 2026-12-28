import json
import re
import unicodedata
from typing import Optional, Union, List

def load_transliteration_data() -> dict:
    with open('slugify_data.json', 'r', encoding='utf-8') as file:
        return json.load(file)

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

    # Replace ignored characters with their original form in the string
    for char in ignore:
        transliterated_string = transliterated_string.replace(char, f'__IGNORE_{ord(char)}__')

    # Remove punctuation and replace whitespace with the separator
    slug = re.sub(r'[^\w\s-]', '', transliterated_string).strip()
    slug = re.sub(r'\s+', separator, slug)

    # Restore ignored characters
    for char in ignore:
        slug = slug.replace(f'__IGNORE_{ord(char)}__', char)

    # Apply casing
    if lowercase:
        slug = slug.lower()

    # Truncate the slug without breaking words
    if truncate is not None:
        words = slug.split(separator)
        truncated_slug = ''
        for word in words:
            if len(truncated_slug) + len(word) + len(separator) > truncate:
                break
            if truncated_slug:
                truncated_slug += separator
            truncated_slug += word
        slug = truncated_slug

    # Return None if the slug is empty or contains only the separator
    if not slug or set(slug) == {separator}:
        return None

    return slug
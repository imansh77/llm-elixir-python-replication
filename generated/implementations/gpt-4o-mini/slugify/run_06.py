import json
import re
import unicodedata
from typing import Optional, Union, List

def load_transliteration_data(file_path: str) -> dict:
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)

def slugify(string: str, **options) -> Optional[str]:
    separator = options.get('separator', '-')
    lowercase = options.get('lowercase', True)
    truncate = options.get('truncate', None)
    ignore = options.get('ignore', [])

    # Load transliteration data
    transliteration_data = load_transliteration_data('slugify_data.json')

    # Normalize the input string
    normalized_string = unicodedata.normalize('NFKD', string)

    # Transliterate characters
    slug_parts = []
    for char in normalized_string:
        codepoint = str(ord(char))
        if codepoint in transliteration_data:
            slug_parts.append(transliteration_data[codepoint])
        elif char.isalnum() or char in ignore:
            slug_parts.append(char)
        elif char.isspace():
            slug_parts.append(' ')
    
    # Join parts and clean up
    slug = ''.join(slug_parts)
    slug = re.sub(r'\s+', ' ', slug).strip()  # Normalize whitespace
    slug = re.sub(r'[^a-zA-Z0-9' + re.escape(separator) + ']', '', slug)  # Remove unwanted chars
    slug = re.sub(r'[' + re.escape(separator) + ']+', separator, slug)  # Replace multiple separators
    slug = slug.strip(separator)  # Trim leading/trailing separators

    if lowercase:
        slug = slug.lower()

    if truncate is not None:
        words = slug.split(separator)
        truncated_slug = []
        current_length = 0
        for word in words:
            if current_length + len(word) + len(truncated_slug) > truncate:
                break
            truncated_slug.append(word)
            current_length += len(word)
        slug = separator.join(truncated_slug)

    return slug if slug else None
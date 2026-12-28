import json
import re
import unicodedata
from pathlib import Path
from typing import Optional, Union, List, Dict

def slugify(string: str, **options) -> Optional[str]:
    # Initialize default options
    separator = options.get('separator', '-')
    lowercase = options.get('lowercase', True)
    truncate = options.get('truncate')
    ignore = options.get('ignore', [])
    
    if not isinstance(string, str):
        raise TypeError("Input must be a string")
    
    if not string.strip():
        return None
    
    # Load transliteration data if available
    translit_data = {}
    try:
        with open(Path(__file__).parent / 'slugify_data.json', 'r', encoding='utf-8') as f:
            translit_data = json.load(f)
    except FileNotFoundError:
        pass

    # Normalize Unicode and process ignore list
    normalized = unicodedata.normalize('NFKC', string)
    ignore_set = set(ignore) if ignore else set()

    # Transliterate characters based on data
    translated = []
    for char in normalized:
        if char in ignore_set:
            translated.append(char)
            continue
        
        codepoint = str(ord(char))
        if codepoint in translit_data:
            translated.append(translit_data[codepoint])
        else:
            translated.append(char)
    
    translated_str = ''.join(translated)
    
    # Replace non-alphanumeric with separator
    slug = re.sub(r'[^\w\s{}]+'.format(re.escape(''.join(ignore_set))), ' ', translated_str)
    slug = re.sub(r'[\s]+', ' ', slug).strip()
    
    # Apply separator
    slug = re.sub(r'\s+', separator, slug)
    
    # Process casing
    if lowercase:
        slug = slug.lower()
    
    # Apply truncation if needed
    if truncate is not None:
        words = slug.split(separator)
        truncated = []
        remaining_length = truncate
        for word in words:
            if remaining_length <= 0:
                break
            if len(word) > remaining_length:
                if remaining_length >= len(separator):
                    word = word[:remaining_length - len(separator)]
                else:
                    word = word[:remaining_length]
            truncated.append(word)
            remaining_length -= len(word) + len(separator)
        slug = separator.join(truncated)
    
    # Final cleanup and validation
    slug = re.sub(r'^{}|{}${}'.format(
        re.escape(separator),
        re.escape(separator),
        re.escape(separator)
    ), '', slug)
    
    if not slug:
        return None
    
    return slug
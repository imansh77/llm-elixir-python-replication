import json
import re
import unicodedata
from pathlib import Path
from typing import Optional, Union, List

def slugify(
    string: str,
    separator: str = "-",
    lowercase: bool = True,
    truncate: Optional[int] = None,
    ignore: Optional[Union[str, List[str]]] = None,
) -> Optional[str]:
    # Load transliteration data
    data_path = Path("slugify_data.json")
    if not data_path.exists():
        raise FileNotFoundError("slugify_data.json not found in the working directory.")
    
    with open(data_path, "r", encoding="utf-8") as f:
        transliteration_map = json.load(f)

    # Normalize Unicode
    string = unicodedata.normalize("NFKC", string)

    # Handle ignore characters
    ignore_set = set(ignore) if ignore else set()

    # Transliterate characters
    slug = []
    for char in string:
        if char in ignore_set:
            slug.append(char)
            continue
        codepoint = str(ord(char))
        if codepoint in transliteration_map:
            slug.append(transliteration_map[codepoint])
        else:
            slug.append(char)

    slug = "".join(slug)

    # Replace non-alphanumeric characters (except ignored ones) with separator
    slug = re.sub(r"[^\w\s" + re.escape("".join(ignore_set)) + "]", separator, slug)

    # Replace whitespace with separator
    slug = re.sub(r"\s+", separator, slug)

    # Remove leading/trailing separators
    slug = slug.strip(separator)

    # Convert to lowercase if specified
    if lowercase:
        slug = slug.lower()

    # Truncate if specified
    if truncate is not None:
        slug_parts = slug.split(separator)
        truncated_slug = []
        length = 0
        for part in slug_parts:
            if length + len(part) + len(separator) > truncate:
                break
            truncated_slug.append(part)
            length += len(part) + len(separator)
        slug = separator.join(truncated_slug)

    # Return None if slug is empty
    return slug if slug else None
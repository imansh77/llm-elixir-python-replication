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

    # Normalize Unicode input
    string = unicodedata.normalize("NFKC", string)

    # Convert ignore to a set for O(1) lookup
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
        elif char.isalnum():
            slug.append(char)
        else:
            slug.append(" ")

    # Join and clean up whitespace
    slug = "".join(slug)
    slug = re.sub(r"\s+", " ", slug).strip()

    # Replace spaces with separator
    slug = re.sub(r"\s", separator, slug)

    # Remove non-alphanumeric characters except separator and ignored chars
    slug = re.sub(
        fr"[^\w{re.escape(separator)}]",
        "",
        slug,
    )

    # Convert to lowercase if specified
    if lowercase:
        slug = slug.lower()

    # Truncate if specified
    if truncate is not None:
        slug = slug[:truncate]
        # Ensure truncation doesn't leave a trailing separator
        slug = slug.rstrip(separator)

    # Return None if slug is empty
    return slug if slug else None
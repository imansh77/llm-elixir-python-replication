import json
import re
import unicodedata
from pathlib import Path

def slugify(string: str, **options) -> str | None:
    # Load transliteration data
    data_path = Path("slugify_data.json")
    if not data_path.exists():
        raise FileNotFoundError("slugify_data.json not found in the working directory.")
    
    with open(data_path, "r", encoding="utf-8") as f:
        transliteration_map = json.load(f)

    # Default options
    separator = options.get("separator", "-")
    lowercase = options.get("lowercase", True)
    truncate = options.get("truncate", None)
    ignore = options.get("ignore", [])
    if isinstance(ignore, str):
        ignore = [ignore]

    # Normalize Unicode
    string = unicodedata.normalize("NFKC", string)

    # Transliterate characters
    transliterated = []
    for char in string:
        if char in ignore:
            transliterated.append(char)
            continue
        codepoint = str(ord(char))
        if codepoint in transliteration_map:
            transliterated.append(transliteration_map[codepoint])
        else:
            transliterated.append(char)
    string = "".join(transliterated)

    # Remove non-alphanumeric characters (except ignored and separator)
    pattern = f"[^a-zA-Z0-9{re.escape(''.join(ignore))}]"
    string = re.sub(pattern, " ", string)

    # Replace whitespace with separator
    string = re.sub(r"\s+", separator, string.strip())

    # Convert to lowercase if specified
    if lowercase:
        string = string.lower()

    # Truncate if specified
    if truncate is not None:
        parts = string.split(separator)
        truncated = []
        length = 0
        for part in parts:
            if length + len(part) + len(separator) <= truncate:
                truncated.append(part)
                length += len(part) + len(separator)
            else:
                break
        string = separator.join(truncated)

    # Return None if the result is empty
    return string if string else None
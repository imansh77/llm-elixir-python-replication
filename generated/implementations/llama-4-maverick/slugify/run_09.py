import json
import re
import unicodedata

def load_transliteration_data() -> dict[str, str]:
    with open("slugify_data.json", "r", encoding="utf-8") as file:
        return json.load(file)

TRANSLITERATION_DATA = load_transliteration_data()

def slugify(
    string: str,
    *,
    separator: str = "-",
    lowercase: bool = True,
    truncate: int | None = None,
    ignore: str | list[str] | None = None,
) -> str | None:
    if not isinstance(string, str):
        raise TypeError("Input must be a string.")

    ignore_chars = set(ignore or [])
    if isinstance(ignore, str):
        ignore_chars = set(ignore)

    # Normalize and transliterate the input string
    normalized_string = unicodedata.normalize("NFD", string)
    transliterated_string = "".join(
        TRANSLITERATION_DATA.get(str(ord(c)), c) for c in normalized_string
    )

    # Remove accents and other diacritics
    transliterated_string = "".join(
        c for c in transliterated_string if not unicodedata.combining(c)
    )

    # Replace ignored characters with their original form
    for char in ignore_chars:
        transliterated_string = transliterated_string.replace(char, f"__{char}__")

    # Remove punctuation and non-alphanumeric characters
    cleaned_string = re.sub(r"[^\w\s-]", "", transliterated_string)

    # Restore ignored characters
    for char in ignore_chars:
        cleaned_string = cleaned_string.replace(f"__{char}__", char)

    # Replace whitespace with the separator
    slug = re.sub(r"\s+", separator, cleaned_string.strip())

    # Remove non-alphanumeric characters except the separator and ignored chars
    slug = re.sub(
        rf"[^\w{re.escape(separator)}{''.join(re.escape(c) for c in ignore_chars)}]",
        "",
        slug,
    )

    if lowercase:
        slug = slug.lower()

    # Truncate the slug without breaking words
    if truncate is not None:
        words = slug.split(separator)
        truncated_slug = []
        length = 0
        for word in words:
            if length + len(word) + len(separator) > truncate:
                break
            truncated_slug.append(word)
            length += len(word) + len(separator)
        slug = separator.join(truncated_slug).rstrip(separator)

    return slug if slug else None
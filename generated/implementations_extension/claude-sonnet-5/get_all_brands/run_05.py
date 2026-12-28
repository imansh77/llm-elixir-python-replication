"""Module for extracting unique, normalized brand names from product data."""


def get_all_brands(products: list) -> list:
    """Return a unique, filtered list of valid brand names from products.

    Args:
        products: A list of dictionaries, each optionally containing
            a 'brand' key whose value is a string or None.

    Returns:
        A list of unique, capitalized brand names in order of first
        appearance. Returns an empty list if no valid brands exist.
    """
    seen: set = set()
    result: list = []

    for product in products:
        brand = product.get('brand')

        if not isinstance(brand, str):
            continue

        stripped_brand = brand.strip()

        if not stripped_brand:
            continue

        normalized_brand = stripped_brand.capitalize()
        lookup_key = normalized_brand.lower()

        if lookup_key not in seen:
            seen.add(lookup_key)
            result.append(normalized_brand)

    return result
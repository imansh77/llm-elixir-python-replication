"""Module for extracting unique, normalized brand names from product data."""


def get_all_brands(products: list) -> list:
    """
    Return a unique, filtered list of valid brand names from a list of products.

    Args:
        products: A list of dictionaries, each potentially containing a
            'brand' key whose value is either a string or None.

    Returns:
        A list of unique, capitalized brand names in order of first
        appearance. Returns an empty list if no valid brands exist.
    """
    seen_keys = set()
    unique_brands = []

    for product in products:
        brand = product.get('brand')

        if not isinstance(brand, str):
            continue

        stripped_brand = brand.strip()

        if not stripped_brand:
            continue

        normalized_key = stripped_brand.lower()

        if normalized_key in seen_keys:
            continue

        seen_keys.add(normalized_key)
        unique_brands.append(stripped_brand.capitalize())

    return unique_brands
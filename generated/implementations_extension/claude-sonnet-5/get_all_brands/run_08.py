"""Module for extracting unique, normalized brand names from product data."""


def get_all_brands(products: list) -> list:
    """Return a unique, filtered list of valid brand names from products.

    Args:
        products: A list of dictionaries, each potentially containing a
            'brand' key whose value is a string or None.

    Returns:
        A list of unique, capitalized brand names in order of first
        appearance. Returns an empty list if no valid brands exist.
    """
    seen: set = set()
    unique_brands: list = []

    for product in products:
        brand = product.get('brand')

        if not isinstance(brand, str):
            continue

        stripped_brand = brand.strip()
        if not stripped_brand:
            continue

        normalized_brand = stripped_brand.capitalize()
        dedup_key = normalized_brand.lower()

        if dedup_key not in seen:
            seen.add(dedup_key)
            unique_brands.append(normalized_brand)

    return unique_brands


if __name__ == '__main__':
    # Example usage demonstrating expected behavior.
    example_products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]
    print(get_all_brands(example_products))
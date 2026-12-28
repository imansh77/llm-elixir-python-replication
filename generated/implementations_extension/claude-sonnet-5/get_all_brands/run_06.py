"""Module for extracting unique, normalized brand names from product data."""


def get_all_brands(products: list) -> list:
    """Return a unique, filtered list of valid brand names from products.

    Args:
        products: A list of dictionaries, each optionally containing a
            'brand' key whose value is a string or None.

    Returns:
        A list of unique, capitalized brand names, in order of first
        appearance. Returns an empty list if no valid brands exist.
    """
    seen_keys: set = set()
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

        if dedup_key not in seen_keys:
            seen_keys.add(dedup_key)
            unique_brands.append(normalized_brand)

    return unique_brands


if __name__ == '__main__':
    # Example 1: Normal case with valid brands
    print(get_all_brands([
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'}
    ]))
    # => ['Brandname1', 'Brandname2', 'Brandname3']

    # Example 2: Only invalid or missing brands
    print(get_all_brands([
        {'brand': None},
        {'brand': ''}
    ]))
    # => []

    # Example 3: Mixed with duplicates and blanks
    print(get_all_brands([
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''}
    ]))
    # => ['Brandname']
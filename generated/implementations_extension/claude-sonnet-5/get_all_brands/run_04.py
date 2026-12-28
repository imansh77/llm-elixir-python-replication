"""Module for extracting unique, normalized brand names from product data."""


def get_all_brands(products: list) -> list:
    """Return a unique, filtered list of valid brand names from products.

    Args:
        products: A list of dictionaries, each potentially containing a
            'brand' key with a string or None value.

    Returns:
        A list of unique, capitalized brand names in order of first
        appearance. Returns an empty list if no valid brands exist.
    """
    seen: set = set()
    brands: list = []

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
            brands.append(normalized_brand)

    return brands


if __name__ == '__main__':
    # 1. Normal case with valid brands
    print(get_all_brands([
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'}
    ]))
    # => ['Brandname1', 'Brandname2', 'Brandname3']

    # 2. Only invalid or missing brands
    print(get_all_brands([
        {'brand': None},
        {'brand': ''}
    ]))
    # => []

    # 3. Mixed with duplicates and blanks
    print(get_all_brands([
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''}
    ]))
    # => ['Brandname']
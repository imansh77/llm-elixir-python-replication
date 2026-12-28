def get_all_brands(products: list) -> list:
    """
    Returns a unique, filtered list of all valid brand names from a list of products.
    Deduplicates case-insensitively, strips whitespace, and normalizes to capitalized format.
    """
    seen = set()
    brands = []
    for product in products:
        brand = product.get('brand')
        if not isinstance(brand, str):
            continue
        brand_stripped = brand.strip()
        if not brand_stripped:
            continue
        brand_lower = brand_stripped.lower()
        if brand_lower in seen:
            continue
        seen.add(brand_lower)
        normalized = brand_stripped.capitalize()
        brands.append(normalized)
    return brands
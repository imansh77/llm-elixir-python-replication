def get_all_brands(products: list) -> list:
    """Extract and normalize unique brand names from a list of products."""
    brand_names = set()
    
    for product in products:
        brand = product.get('brand')
        if isinstance(brand, str) and brand.strip():
            normalized = brand.strip().capitalize()
            brand_names.add(normalized)
    
    return sorted(brand_names) if brand_names else []
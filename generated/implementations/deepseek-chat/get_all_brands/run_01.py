def get_all_brands(products: list) -> list:
    """Extract and return a sorted list of unique brand names from products.
    
    Args:
        products: List of product dictionaries containing 'brand' keys.
        
    Returns:
        List of unique brand names with normalized capitalization and no duplicates.
    """
    if not products:
        return []
    
    brands = set()
    for product in products:
        brand = product.get('brand')
        if isinstance(brand, str):
            normalized_brand = brand.strip()
            if normalized_brand:
                brands.add(normalized_brand.capitalize())
    
    return sorted(brands)
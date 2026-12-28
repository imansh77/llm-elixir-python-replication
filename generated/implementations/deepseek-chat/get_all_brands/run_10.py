def get_all_brands(products: list) -> list:
    brands = set()
    
    for product in products:
        brand = product.get('brand')
        if isinstance(brand, str):
            brand = brand.strip()
            if brand:  # non-empty string after stripping
                brands.add(brand.lower())
    
    # Convert to capitalized format and return sorted list for consistency
    return sorted(brand.capitalize() for brand in brands)
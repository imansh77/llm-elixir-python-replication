def get_all_brands(products: list) -> list:
    """Extracts unique, normalized brand names from a list of products."""
    brands = set()
    
    for product in products:
        brand = product.get('brand')
        if isinstance(brand, str) and (brand := brand.strip()):
            normalized_brand = brand.capitalize()
            brands.add(normalized_brand)
    
    return sorted(brands) if brands else []
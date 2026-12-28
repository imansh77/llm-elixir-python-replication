def get_all_brands(products: list) -> list:
    brands = set()
    
    for product in products:
        brand = product.get('brand')
        if isinstance(brand, str):
            brand = brand.strip()
            if brand:
                brands.add(brand.lower())
    
    return sorted([brand.capitalize() for brand in brands])
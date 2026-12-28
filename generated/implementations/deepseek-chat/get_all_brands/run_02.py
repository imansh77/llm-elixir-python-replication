def get_all_brands(products: list) -> list:
    brands = set()
    for product in products:
        brand = product.get('brand')
        if isinstance(brand, str) and brand.strip():
            normalized_brand = brand.strip().capitalize()
            brands.add(normalized_brand)
    return sorted(brands) if brands else []
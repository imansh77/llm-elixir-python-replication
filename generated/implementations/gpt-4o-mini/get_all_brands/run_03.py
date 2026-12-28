def get_all_brands(products: list) -> list:
    unique_brands = set()

    for product in products:
        brand = product.get('brand')
        if isinstance(brand, str) and brand.strip():
            normalized_brand = brand.strip().capitalize()
            unique_brands.add(normalized_brand.lower())

    return [brand.capitalize() for brand in unique_brands]

# Example usage
if __name__ == '__main__':
    print(get_all_brands([
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'}
    ]))  # => ['Brandname1', 'Brandname2', 'Brandname3']

    print(get_all_brands([
        {'brand': None},
        {'brand': ''}
    ]))  # => []

    print(get_all_brands([
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''}
    ]))  # => ['Brandname']
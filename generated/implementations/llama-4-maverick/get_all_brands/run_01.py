def get_all_brands(products: list) -> list:
    """Returns a list of unique brand names from a list of products."""
    # Extract brand values, strip whitespace, and normalize to title case
    brands = (product.get('brand', '').strip().title() for product in products)
    
    # Filter out empty strings and None values
    valid_brands = (brand for brand in brands if brand)
    
    # Use a set for case-insensitive deduplication
    unique_brands = set(valid_brands)
    
    # Convert the set back to a list and return
    return list(unique_brands)
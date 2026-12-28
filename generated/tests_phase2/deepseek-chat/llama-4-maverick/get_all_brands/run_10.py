from implementation import get_all_brands

def test_get_all_brands_normal_case():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']

def test_get_all_brands_only_invalid_or_missing_brands():
    products = [
        {'brand': None},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []

def test_get_all_brands_mixed_with_duplicates_and_blanks():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_get_all_brands_empty_input():
    products = []
    assert get_all_brands(products) == []

def test_get_all_brands_case_insensitivity():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_get_all_brands_normalization():
    products = [
        {'brand': ' brand name '},
        {'brand': 'Brand Name'},
    ]
    assert get_all_brands(products) == ['Brand Name']

def test_get_all_brands_no_brand_key():
    products = [
        {},
        {'name': 'Product1'},
    ]
    assert get_all_brands(products) == []

def test_get_all_brands_mixed_valid_and_invalid():
    products = [
        {'brand': 'Brand1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brand2'},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2']
from implementation import get_all_brands

def test_normal_case_with_valid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']

def test_only_invalid_or_missing_brands():
    products = [
        {'brand': None},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []

def test_mixed_with_duplicates_and_blanks():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_empty_input_list():
    products = []
    assert get_all_brands(products) == []

def test_case_insensitivity_and_normalization():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
        {'brand': ' brandname '},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_whitespace_handling():
    products = [
        {'brand': ' brand name '},
        {'brand': 'Brand Name'},
        {'brand': 'BRAND NAME'},
    ]
    assert get_all_brands(products) == ['Brand name']

def test_no_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]
    assert get_all_brands(products) == []

def test_mixed_valid_and_invalid_brands():
    products = [
        {'brand': 'Brand1'},
        {'brand': None},
        {'brand': 'Brand2'},
        {'brand': ''},
        {'brand': 'Brand3'},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2', 'Brand3']
from implementation import get_all_brands

def test_get_all_brands_normal_case():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    expected = ['Brandname1', 'Brandname2', 'Brandname3']
    assert get_all_brands(products) == expected

def test_get_all_brands_only_invalid_or_missing_brands():
    products = [
        {'brand': None},
        {'brand': ''},
    ]
    expected = []
    assert get_all_brands(products) == expected

def test_get_all_brands_mixed_with_duplicates_and_blanks():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_empty_input():
    products = []
    expected = []
    assert get_all_brands(products) == expected

def test_get_all_brands_case_insensitivity():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_whitespace_handling():
    products = [
        {'brand': ' brandname '},
        {'brand': 'Brandname'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_normalization():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_no_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]
    expected = []
    assert get_all_brands(products) == expected

def test_get_all_brands_mixed_valid_and_invalid():
    products = [
        {'brand': 'Brandname1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brandname2'},
    ]
    expected = ['Brandname1', 'Brandname2']
    assert get_all_brands(products) == expected
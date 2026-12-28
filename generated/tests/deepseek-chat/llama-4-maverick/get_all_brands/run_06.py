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

def test_get_all_brands_whitespace_normalization():
    products = [
        {'brand': ' brandname '},
        {'brand': 'Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_get_all_brands_missing_brand_key():
    products = [
        {},
        {'brand': 'Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_get_all_brands_all_empty_strings():
    products = [
        {'brand': ''},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []

def test_get_all_brands_all_none():
    products = [
        {'brand': None},
        {'brand': None},
    ]
    assert get_all_brands(products) == []

def test_get_all_brands_mixed_case_and_whitespace():
    products = [
        {'brand': ' brandname '},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
    ]
    assert get_all_brands(products) == ['Brandname']
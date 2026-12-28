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
    ]
    assert get_all_brands(products) == ['Brandname']

def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_whitespace_in_brand_names():
    products = [
        {'brand': ' Brandname '},
        {'brand': 'Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_multiple_products_with_same_brand():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'Brandname'},
        {'brand': 'Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_mixed_valid_and_invalid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brandname2'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2']
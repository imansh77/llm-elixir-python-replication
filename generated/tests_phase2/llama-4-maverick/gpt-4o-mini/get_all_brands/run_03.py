# test_implementation.py
from implementation import get_all_brands

def test_get_all_brands_normal_case():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    expected = ['Brandname1', 'Brandname2', 'Brandname3']
    assert get_all_brands(products) == expected

def test_get_all_brands_only_invalid_brands():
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

def test_get_all_brands_empty_list():
    products = []
    expected = []
    assert get_all_brands(products) == expected

def test_get_all_brands_case_insensitivity():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrAnDNAme'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_strip_whitespace():
    products = [
        {'brand': ' Brandname '},
        {'brand': 'Brandname'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'Brandname'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_non_string_brand_value():
    products = [
        {'brand': 123},
        {'brand': 'Brandname'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected
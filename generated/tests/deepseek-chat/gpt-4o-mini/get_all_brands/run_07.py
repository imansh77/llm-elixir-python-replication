import pytest
from implementation import get_all_brands

def test_normal_case_with_valid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'}
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']

def test_only_invalid_or_missing_brands():
    products = [
        {'brand': None},
        {'brand': ''}
    ]
    assert get_all_brands(products) == []

def test_mixed_with_duplicates_and_blanks():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''}
    ]
    assert get_all_brands(products) == ['Brandname']

def test_empty_input_list():
    assert get_all_brands([]) == []

def test_case_insensitivity_and_normalization():
    products = [
        {'brand': ' brandOne '},
        {'brand': 'BRANDONE'},
        {'brand': 'brandone'},
        {'brand': 'BrandTwo'},
        {'brand': 'brandtwo '}
    ]
    result = get_all_brands(products)
    assert sorted(result) == ['Brandone', 'Brandtwo']

def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'ValidBrand'}
    ]
    assert get_all_brands(products) == ['Validbrand']

def test_all_none_brands():
    products = [
        {'brand': None},
        {'brand': None}
    ]
    assert get_all_brands(products) == []

def test_all_empty_string_brands():
    products = [
        {'brand': ''},
        {'brand': ''}
    ]
    assert get_all_brands(products) == []

def test_non_string_brands():
    products = [
        {'brand': 123},
        {'brand': True},
        {'brand': ['array']}
    ]
    assert get_all_brands(products) == []

def test_whitespace_only_brands():
    products = [
        {'brand': ' '},
        {'brand': '    '}
    ]
    assert get_all_brands(products) == []

def test_mixed_valid_and_invalid():
    products = [
        {'brand': 'GoodBrand'},
        {'brand': None},
        {'brand': ''},
        {'brand': '   '},
        {'brand': 'AnotherGoodBrand'},
        {'brand': 'goodbrand'}
    ]
    result = get_all_brands(products)
    assert sorted(result) == ['Anothergoodbrand', 'Goodbrand']
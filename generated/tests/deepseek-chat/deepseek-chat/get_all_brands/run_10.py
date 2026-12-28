import pytest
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
    assert get_all_brands([]) == []

def test_case_insensitivity_and_normalization():
    products = [
        {'brand': 'BRAND1'},
        {'brand': 'brand1'},
        {'brand': ' Brand1 '},
        {'brand': 'bRaNd2'},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2']

def test_non_string_brands_ignored():
    products = [
        {'brand': 123},
        {'brand': True},
        {'brand': []},
        {'brand': 'Valid'},
    ]
    assert get_all_brands(products) == ['Valid']

def test_all_empty_strings():
    products = [
        {'brand': ''},
        {'brand': '   '},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []

def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'ValidBrand'},
        {'price': 100},
    ]
    assert get_all_brands(products) == ['Validbrand']
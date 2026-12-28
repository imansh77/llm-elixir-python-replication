import pytest
from implementation import get_all_brands

def test_normal_case_with_valid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert sorted(get_all_brands(products)) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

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

def test_case_insensitivity():
    products = [
        {'brand': 'BrandName'},
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_normalization():
    products = [
        {'brand': '  brand name  '},
        {'brand': 'BrAnD NaMe'},
    ]
    assert get_all_brands(products) == ['Brand name']

def test_no_brand_key():
    products = [
        {'name': 'Product 1'},
        {'name': 'Product 2'},
    ]
    assert get_all_brands(products) == []

def test_mixed_brand_key_cases():
    products = [
        {'brand': 'Brand'},
        {'BRAND': 'Other Brand'},
        {'Brand': 'Another Brand'},
    ]
    assert get_all_brands(products) == ['Brand']

def test_non_string_brands():
    products = [
        {'brand': 123},
        {'brand': True},
        {'brand': {'nested': 'dict'}},
    ]
    assert get_all_brands(products) == []

def test_whitespace_only_brands():
    products = [
        {'brand': ' '},
        {'brand': '\t'},
        {'brand': '\n'},
    ]
    assert get_all_brands(products) == []
import pytest
from implementation import get_all_brands

def test_normal_case_with_valid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    expected = ['Brandname1', 'Brandname2', 'Brandname3']
    assert get_all_brands(products) == expected

def test_only_invalid_or_missing_brands():
    products = [
        {'brand': None},
        {'brand': ''},
    ]
    expected = []
    assert get_all_brands(products) == expected

def test_mixed_with_duplicates_and_blanks():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_empty_input_list():
    products = []
    expected = []
    assert get_all_brands(products) == expected

def test_case_insensitivity_and_normalization():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
        {'brand': ' brandname '},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]
    expected = []
    assert get_all_brands(products) == expected

def test_mixed_valid_and_invalid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brandname2'},
    ]
    expected = ['Brandname1', 'Brandname2']
    assert get_all_brands(products) == expected

def test_whitespace_in_brand_names():
    products = [
        {'brand': ' Brandname1 '},
        {'brand': 'Brandname2'},
        {'brand': ' Brandname3 '},
    ]
    expected = ['Brandname1', 'Brandname2', 'Brandname3']
    assert get_all_brands(products) == expected
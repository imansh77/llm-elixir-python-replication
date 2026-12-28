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

def test_case_insensitive_deduplication():
    products = [
        {'brand': 'bRand'},
        {'brand': 'BRAND'},
        {'brand': 'brand'}
    ]
    assert get_all_brands(products) == ['Brand']

def test_whitespace_normalization():
    products = [
        {'brand': '  brand  '},
        {'brand': ' brand '}
    ]
    assert get_all_brands(products) == ['Brand']

def test_missing_brand_key():
    products = [
        {},
        {'name': 'product1'}
    ]
    assert get_all_brands(products) == []

def test_title_case_normalization():
    products = [
        {'brand': 'john doe'},
        {'brand': 'JOHN DOE'},
        {'brand': 'John Doe'}
    ]
    assert get_all_brands(products) == ['John Doe']
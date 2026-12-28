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

def test_case_insensitive_deduplication():
    products = [
        {'brand': 'apple'},
        {'brand': 'Apple'},
        {'brand': 'APPLE'},
    ]
    assert get_all_brands(products) == ['Apple']

def test_whitespace_normalization():
    products = [
        {'brand': '  brand  '},
        {'brand': 'brand'},
    ]
    assert get_all_brands(products) == ['Brand']

def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'Brand1'},
    ]
    assert get_all_brands(products) == ['Brand1']

def test_title_case_normalization():
    products = [
        {'brand': 'john doe'},
        {'brand': 'JANE DOE'},
    ]
    assert sorted(get_all_brands(products)) == sorted(['John Doe', 'Jane Doe'])

def test_mixed_valid_and_invalid():
    products = [
        {'brand': 'valid'},
        {'brand': ''},
        {'brand': None},
        {'brand': '  '},
        {'brand': 'VALID'},
    ]
    assert get_all_brands(products) == ['Valid']
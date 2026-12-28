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
        {'brand': 'brand'},
        {'brand': 'Brand'},
        {'brand': 'BRAND'},
    ]
    assert get_all_brands(products) == ['Brand']

def test_whitespace_handling():
    products = [
        {'brand': ' brand '},
        {'brand': 'brand'},
    ]
    assert get_all_brands(products) == ['Brand']

def test_normalization_to_capitalized_format():
    products = [
        {'brand': 'lowercase'},
        {'brand': 'UPPERCASE'},
        {'brand': 'MixedCase'},
    ]
    assert get_all_brands(products) == ['Lowercase', 'Uppercase', 'Mixedcase']

def test_empty_string_brand():
    products = [
        {'brand': ''},
        {'brand': 'valid'},
    ]
    assert get_all_brands(products) == ['Valid']

def test_none_brand():
    products = [
        {'brand': None},
        {'brand': 'valid'},
    ]
    assert get_all_brands(products) == ['Valid']

def test_missing_brand_key():
    products = [
        {},
        {'brand': 'valid'},
    ]
    assert get_all_brands(products) == ['Valid']

def test_all_none_or_empty():
    products = [
        {'brand': None},
        {'brand': ''},
        {},
    ]
    assert get_all_brands(products) == []
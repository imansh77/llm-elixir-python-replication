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
    products = []
    assert get_all_brands(products) == []

def test_case_insensitivity_and_normalization():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
        {'brand': ' brandname '},
    ]
    assert get_all_brands(products) == ['Brandname']

def test_mixed_valid_and_invalid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': None},
        {'brand': 'Brandname2'},
        {'brand': ''},
        {'brand': 'Brandname3'},
    ]
    expected = ['Brandname1', 'Brandname2', 'Brandname3']
    assert get_all_brands(products) == expected

def test_all_empty_strings():
    products = [
        {'brand': ''},
        {'brand': ''},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []

def test_all_none_values():
    products = [
        {'brand': None},
        {'brand': None},
        {'brand': None},
    ]
    assert get_all_brands(products) == []

def test_mixed_case_and_spaces():
    products = [
        {'brand': ' brandName '},
        {'brand': 'BRANDname'},
        {'brand': 'Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']
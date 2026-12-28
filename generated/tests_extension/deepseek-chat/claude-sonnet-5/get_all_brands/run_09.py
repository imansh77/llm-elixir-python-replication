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


def test_case_insensitivity():
    products = [
        {'brand': 'BRAND'},
        {'brand': 'brand'},
        {'brand': 'Brand'},
        {'brand': ' bRaNd '}
    ]
    assert get_all_brands(products) == ['Brand']


def test_order_preservation():
    products = [
        {'brand': 'Brand1'},
        {'brand': 'Brand2'},
        {'brand': 'Brand1'},
        {'brand': 'Brand3'},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2', 'Brand3']


def test_whitespace_handling():
    products = [
        {'brand': '  brand  '},
        {'brand': 'brand'},
        {'brand': ' BRAND '},
    ]
    assert get_all_brands(products) == ['Brand']


def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'Brand1'},
        {'description': 'Test product'}
    ]
    assert get_all_brands(products) == ['Brand1']


def test_all_empty_strings():
    products = [
        {'brand': ''},
        {'brand': ' '},
        {'brand': '  '}
    ]
    assert get_all_brands(products) == []


def test_all_none_values():
    products = [
        {'brand': None},
        {'brand': None},
        {'brand': None}
    ]
    assert get_all_brands(products) == []
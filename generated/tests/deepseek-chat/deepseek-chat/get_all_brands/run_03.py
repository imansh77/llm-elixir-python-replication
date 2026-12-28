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


def test_case_insensitivity_and_normalization():
    products = [
        {'brand': '  brandname  '},
        {'brand': 'BRANDNAME'},
        {'brand': 'brandName'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_products_without_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]
    assert get_all_brands(products) == []


def test_mixed_valid_and_invalid_brands():
    products = [
        {'brand': 'Valid1'},
        {'brand': None},
        {'brand': 'Valid2'},
        {'brand': ''},
        {'brand': '  valid1  '},
    ]
    assert get_all_brands(products) == ['Valid1', 'Valid2']


def test_whitespace_only_brands():
    products = [
        {'brand': '   '},
        {'brand': '\t'},
        {'brand': '\n'},
    ]
    assert get_all_brands(products) == []
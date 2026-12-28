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
        {'brand': '  lowercase  '},
        {'brand': 'UPPERCASE'},
        {'brand': 'MiXeDcAsE'},
        {'brand': '  lowercase'},
    ]
    assert get_all_brands(products) == ['Lowercase', 'Mixedcase', 'Uppercase']


def test_products_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2', 'brand': 'ValidBrand'},
    ]
    assert get_all_brands(products) == ['Validbrand']


def test_multiple_duplicates_with_whitespace():
    products = [
        {'brand': '  brand  '},
        {'brand': 'BRAND'},
        {'brand': 'Brand'},
        {'brand': ' brand '},
    ]
    assert get_all_brands(products) == ['Brand']
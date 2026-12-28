import pytest
from implementation import get_all_brands


def test_get_all_brands_normal_case():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']


def test_get_all_brands_only_invalid_or_missing_brands():
    products = [
        {'brand': None},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []


def test_get_all_brands_mixed_with_duplicates_and_blanks():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_get_all_brands_empty_input():
    assert get_all_brands([]) == []


def test_get_all_brands_case_insensitivity():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrandName'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_get_all_brands_whitespace_handling():
    products = [
        {'brand': '  brandname  '},
        {'brand': 'brandname  '},
        {'brand': '  brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_get_all_brands_no_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]
    assert get_all_brands(products) == []


def test_get_all_brands_mixed_valid_and_invalid():
    products = [
        {'brand': 'Brand1'},
        {'brand': None},
        {'brand': 'Brand2'},
        {'brand': ''},
        {'brand': 'Brand3'},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2', 'Brand3']


def test_get_all_brands_single_valid_brand():
    products = [
        {'brand': 'Brand1'},
    ]
    assert get_all_brands(products) == ['Brand1']


def test_get_all_brands_single_invalid_brand():
    products = [
        {'brand': None},
    ]
    assert get_all_brands(products) == []
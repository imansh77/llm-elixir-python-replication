import pytest
from implementation import get_all_brands


def test_get_all_brands_normal_case():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']


def test_get_all_brands_only_invalid_brands():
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


def test_get_all_brands_case_normalization():
    products = [
        {'brand': 'BRAND1'},
        {'brand': 'brand1'},
        {'brand': ' Brand1 '},
        {'brand': 'bRaNd2'},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2']


def test_get_all_brands_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'Brand1'},
        {'name': 'Product2'},
    ]
    assert get_all_brands(products) == ['Brand1']


def test_get_all_brands_all_blank_strings():
    products = [
        {'brand': ''},
        {'brand': ' '},
        {'brand': '\t'},
    ]
    assert get_all_brands(products) == []
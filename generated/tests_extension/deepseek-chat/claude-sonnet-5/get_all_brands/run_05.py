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
        {'brand': 'apple'},
        {'brand': 'Apple'},
        {'brand': 'APPLE'},
    ]
    assert get_all_brands(products) == ['Apple']


def test_normalization_and_whitespace_handling():
    products = [
        {'brand': '  brand name  '},
        {'brand': 'Brand Name'},
        {'brand': 'BRAND NAME'},
    ]
    assert get_all_brands(products) == ['Brand name']


def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'ValidBrand'},
        {'price': 100},
    ]
    assert get_all_brands(products) == ['Validbrand']


def test_mixed_valid_and_invalid():
    products = [
        {'brand': 'Valid1'},
        {'brand': ''},
        {'brand': None},
        {'brand': 'Valid2'},
        {'brand': 'valid1'},
    ]
    assert get_all_brands(products) == ['Valid1', 'Valid2']
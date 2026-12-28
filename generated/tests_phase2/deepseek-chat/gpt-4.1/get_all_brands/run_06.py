import pytest
from implementation import get_all_brands


def test_get_all_brands_normal_case():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']


def test_get_all_brands_only_invalid_or_missing():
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


def test_get_all_brands_case_insensitive_deduplication():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_get_all_brands_whitespace_handling():
    products = [
        {'brand': '  Brandname  '},
        {'brand': 'Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_get_all_brands_normalization_to_capitalized():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_get_all_brands_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_get_all_brands_mixed_valid_and_invalid():
    products = [
        {'brand': 'Brandname1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Brandname2'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2']
import pytest
from implementation import get_all_brands


def test_empty_input():
    assert get_all_brands([]) == []


def test_all_none_or_empty_brands():
    assert get_all_brands([{'brand': None}]) == []
    assert get_all_brands([{'brand': ''}]) == []
    assert get_all_brands([{'brand': None}, {'brand': ''}]) == []


def test_unique_brands():
    products = [
        {'brand': 'Brand1'},
        {'brand': 'Brand2'},
        {'brand': 'Brand3'},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2', 'Brand3']


def test_case_insensitive_deduplication():
    products = [
        {'brand': 'brand'},
        {'brand': 'BRAND'},
        {'brand': 'Brand'},
    ]
    assert get_all_brands(products) == ['Brand']


def test_mixed_valid_and_invalid():
    products = [
        {'brand': 'valid1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'valid2'},
        {'brand': 'VALID2'},
    ]
    assert get_all_brands(products) == ['Valid1', 'Valid2']


def test_whitespace_normalization():
    products = [
        {'brand': '  brand  '},
        {'brand': 'brand'},
    ]
    assert get_all_brands(products) == ['Brand']


def test_capitalization_normalization():
    products = [
        {'brand': 'bRaNd'},
        {'brand': 'BrAnD'},
    ]
    assert get_all_brands(products) == ['Brand']


def test_sorted_output():
    products = [
        {'brand': 'Zebra'},
        {'brand': 'apple'},
        {'brand': 'Banana'},
    ]
    assert get_all_brands(products) == ['Apple', 'Banana', 'Zebra']
import pytest
from implementation import get_all_brands


def test_normal_case_with_valid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']


def test_normal_case_with_empty_list():
    assert get_all_brands([]) == []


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


def test_case_insensitivity_and_normalization():
    products = [
        {'brand': '  lowercase  '},
        {'brand': 'UPPERCASE'},
        {'brand': 'MiXeDcAsE'},
        {'brand': '  mixedcase  '},
    ]
    assert get_all_brands(products) == ['Lowercase', 'Mixedcase', 'Uppercase']


def test_leading_and_trailing_spaces():
    products = [
        {'brand': '  brand1'},
        {'brand': 'brand2  '},
        {'brand': '  brand3  '},
    ]
    assert get_all_brands(products) == ['Brand1', 'Brand2', 'Brand3']


def test_no_brand_key_in_products():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]
    assert get_all_brands(products) == []


def test_duplicate_brands_with_different_cases():
    products = [
        {'brand': 'Sony'},
        {'brand': 'SONY'},
        {'brand': 'sony'},
        {'brand': ' SoNy '},
    ]
    assert get_all_brands(products) == ['Sony']


def test_empty_string_as_brand():
    products = [
        {'brand': ''},
        {'brand': ''},
        {'brand': '   '},
    ]
    assert get_all_brands(products) == []
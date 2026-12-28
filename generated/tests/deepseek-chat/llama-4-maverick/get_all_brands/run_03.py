import pytest
from implementation import get_all_brands


def test_normal_case_with_valid_brands():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']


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
        {'brand': '  BRANDname  '},
        {'brand': 'brandNAME'},
        {'brand': 'BrandName'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_whitespace_handling():
    products = [
        {'brand': '  Brand Name  '},
        {'brand': 'Brand Name'},
    ]
    assert get_all_brands(products) == ['Brand Name']


def test_no_brand_key_in_product():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]
    assert get_all_brands(products) == []


def test_mixed_valid_and_invalid():
    products = [
        {'brand': 'Valid1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Valid2'},
        {'brand': 'Valid1'},
    ]
    assert sorted(get_all_brands(products)) == sorted(['Valid1', 'Valid2'])


def test_all_empty_strings():
    products = [
        {'brand': ''},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []


def test_single_valid_brand():
    products = [
        {'brand': 'Apple'},
    ]
    assert get_all_brands(products) == ['Apple']
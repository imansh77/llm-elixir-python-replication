import pytest
from implementation import get_all_brands


def test_empty_input():
    assert get_all_brands([]) == []


def test_all_none_or_empty_brands():
    assert get_all_brands([{'brand': None}]) == []
    assert get_all_brands([{'brand': ''}]) == []
    assert get_all_brands([{'brand': None}, {'brand': ''}]) == []


def test_valid_brands_without_duplicates():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    assert sorted(get_all_brands(products)) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])


def test_case_insensitive_deduplication():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme'},
        {'brand': 'BRANDNAME'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_whitespace_normalization():
    products = [
        {'brand': ' Brandname '},
        {'brand': 'Brandname  '},
        {'brand': '  Brandname'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_mixed_valid_and_invalid():
    products = [
        {'brand': 'Valid1'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'Valid2'},
        {'brand': 'valid2'},
    ]
    assert sorted(get_all_brands(products)) == sorted(['Valid1', 'Valid2'])


def test_capitalization_normalization():
    products = [
        {'brand': 'brandname'},
        {'brand': 'Brandname'},
        {'brand': 'BRANDNAME'},
    ]
    assert get_all_brands(products) == ['Brandname']


def test_no_brand_key():
    with pytest.raises(KeyError):
        get_all_brands([{}])
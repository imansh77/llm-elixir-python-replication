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

def test_empty_input():
    assert get_all_brands([]) == []

def test_case_insensitivity_and_normalization():
    products = [
        {'brand': ' brandOne '},
        {'brand': 'Brandone'},
        {'brand': 'BRANDONE'},
        {'brand': ' brandTwo '},
    ]
    assert get_all_brands(products) == ['Brandone', 'Brandtwo']

def test_whitespace_only_brands():
    products = [
        {'brand': ' '},
        {'brand': '   '},
        {'brand': ''},
    ]
    assert get_all_brands(products) == []

def test_no_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2'},
    ]
    assert get_all_brands(products) == []

def test_mixed_valid_and_invalid():
    products = [
        {'brand': 'ValidBrand'},
        {'brand': None},
        {'brand': 'AnotherValid'},
        {'brand': ''},
        {'brand': ' validButMessy '},
    ]
    assert get_all_brands(products) == ['Validbrand', 'Anothervalid', 'Validbutmessy']
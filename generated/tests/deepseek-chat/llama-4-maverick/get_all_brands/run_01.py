import pytest
from implementation import get_all_brands


@pytest.fixture
def empty_products():
    return []


@pytest.fixture
def no_valid_brands():
    return [
        {'brand': None},
        {'brand': ''},
    ]


@pytest.fixture
def valid_brands():
    return [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]


@pytest.fixture
def mixed_brands():
    return [
        {'brand': 'Brandname '},
        {'brand': 'BrAnDNAme'},
        {'brand': 'brandname'},
        {'brand': None},
        {'brand': ''},
    ]


def test_empty_products_list(empty_products):
    assert get_all_brands(empty_products) == []


def test_no_valid_brands(no_valid_brands):
    assert get_all_brands(no_valid_brands) == []


def test_valid_brands(valid_brands):
    result = get_all_brands(valid_brands)
    expected = ['Brandname1', 'Brandname2', 'Brandname3']
    assert sorted(result) == sorted(expected)


def test_mixed_brands(mixed_brands):
    assert get_all_brands(mixed_brands) == ['Brandname']


def test_case_insensitivity():
    products = [
        {'brand': 'apple'},
        {'brand': 'APPLE'},
        {'brand': 'Apple'},
    ]
    assert get_all_brands(products) == ['Apple']


def test_whitespace_normalization():
    products = [
        {'brand': '  brand  '},
        {'brand': 'brand '},
        {'brand': ' brand'},
    ]
    assert get_all_brands(products) == ['Brand']


def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'name': 'Product2', 'brand': None},
    ]
    assert get_all_brands(products) == []
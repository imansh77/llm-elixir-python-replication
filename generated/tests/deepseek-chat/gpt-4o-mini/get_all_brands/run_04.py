import pytest
from implementation import get_all_brands


@pytest.fixture
def products_with_valid_brands():
    return [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'}
    ]


@pytest.fixture
def products_with_invalid_brands():
    return [
        {'brand': None},
        {'brand': ''}
    ]


@pytest.fixture
def products_with_mixed_brands():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''}
    ]


@pytest.fixture
def empty_products_list():
    return []


def test_valid_brands(products_with_valid_brands):
    result = get_all_brands(products_with_valid_brands)
    assert sorted(result) == ['Brandname1', 'Brandname2', 'Brandname3']


def test_invalid_brands(products_with_invalid_brands):
    result = get_all_brands(products_with_invalid_brands)
    assert result == []


def test_mixed_brands(products_with_mixed_brands):
    result = get_all_brands(products_with_mixed_brands)
    assert result == ['Brandname']


def test_empty_list(empty_products_list):
    result = get_all_brands(empty_products_list)
    assert result == []


def test_case_insensitivity():
    products = [
        {'brand': 'brandOne'},
        {'brand': 'BrandONE'},
        {'brand': 'Brandone'},
        {'brand': 'BRANDONE'}
    ]
    result = get_all_brands(products)
    assert result == ['Brandone']


def test_whitespace_normalization():
    products = [
        {'brand': ' brand '},
        {'brand': 'Brand '},
        {'brand': ' Brand'},
    ]
    result = get_all_brands(products)
    assert result == ['Brand']


def test_no_brand_key():
    products = [
        {'name': 'Product 1'},
        {'name': 'Product 2'}
    ]
    result = get_all_brands(products)
    assert result == []
import pytest
from implementation import get_all_brands


@pytest.fixture
def sample_products():
    return [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]


@pytest.fixture
def mixed_case_products():
    return [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]


@pytest.fixture
def invalid_brand_products():
    return [
        {'brand': None},
        {'brand': ''},
    ]


@pytest.fixture
def empty_products():
    return []


def test_normal_case_with_valid_brands(sample_products):
    result = get_all_brands(sample_products)
    assert result == ['Brandname1', 'Brandname2', 'Brandname3']


def test_mixed_case_with_duplicates(mixed_case_products):
    result = get_all_brands(mixed_case_products)
    assert result == ['Brandname']


def test_only_invalid_or_missing_brands(invalid_brand_products):
    result = get_all_brands(invalid_brand_products)
    assert result == []


def test_empty_input_list(empty_products):
    result = get_all_brands(empty_products)
    assert result == []


def test_order_preserved():
    products = [
        {'brand': 'BrandB'},
        {'brand': 'BrandA'},
        {'brand': 'branda'},
    ]
    result = get_all_brands(products)
    assert result == ['Brandb', 'Branda']


def test_normalization():
    products = [
        {'brand': '  brand with spaces  '},
        {'brand': 'BRAND IN UPPER'},
        {'brand': 'brand in lower'},
    ]
    result = get_all_brands(products)
    assert result == ['Brand with spaces', 'Brand in upper', 'Brand in lower']


def test_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'ValidBrand'},
    ]
    result = get_all_brands(products)
    assert result == ['Validbrand']


def test_all_empty_strings():
    products = [
        {'brand': ''},
        {'brand': ''},
    ]
    result = get_all_brands(products)
    assert result == []
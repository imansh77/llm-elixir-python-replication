import pytest
from implementation import get_all_brands


@pytest.fixture
def valid_products():
    return [
        {"brand": "Brandname1"},
        {"brand": "Brandname2"},
        {"brand": "Brandname3"},
    ]


@pytest.fixture
def mixed_products():
    return [
        {"brand": "Brandname"},
        {"brand": "BrAnDNAme "},
        {"brand": "Brandname"},
        {"brand": None},
        {"brand": ""},
    ]


@pytest.fixture
def invalid_products():
    return [
        {"brand": None},
        {"brand": ""},
    ]


@pytest.fixture
def empty_products():
    return []


def test_valid_brands(valid_products):
    result = get_all_brands(valid_products)
    assert result == ["Brandname1", "Brandname2", "Brandname3"]


def test_mixed_brands(mixed_products):
    result = get_all_brands(mixed_products)
    assert result == ["Brandname"]


def test_invalid_brands(invalid_products):
    result = get_all_brands(invalid_products)
    assert result == []


def test_empty_products(empty_products):
    result = get_all_brands(empty_products)
    assert result == []


def test_case_insensitive_deduplication():
    products = [
        {"brand": "apple"},
        {"brand": "Apple"},
        {"brand": "APPLE"},
    ]
    result = get_all_brands(products)
    assert result == ["Apple"]


def test_whitespace_normalization():
    products = [
        {"brand": "  brand  "},
        {"brand": "brand"},
    ]
    result = get_all_brands(products)
    assert result == ["Brand"]


def test_missing_brand_key():
    products = [
        {"name": "Product1"},
        {"name": "Product2"},
    ]
    result = get_all_brands(products)
    assert result == []
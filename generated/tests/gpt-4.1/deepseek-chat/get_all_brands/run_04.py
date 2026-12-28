```python
# test_get_all_brands.py

import pytest
from implementation import get_all_brands

@pytest.fixture
def products_with_valid_brands():
    return [
        {'brand': 'BrandA'},
        {'brand': 'BrandB'},
        {'brand': 'BrandC'},
    ]

@pytest.fixture
def products_with_invalid_brands():
    return [
        {'brand': None},
        {'brand': ''},
        {'brand': '   '},
        {'brand': None},
    ]

@pytest.fixture
def products_with_duplicates_and_case_variants():
    return [
        {'brand': 'BrandX'},
        {'brand': 'brandx'},
        {'brand': 'BRANDX'},
        {'brand': ' Brandx '},
        {'brand': 'brandX'},
    ]

@pytest.fixture
def products_with_mixed_valid_and_invalid():
    return [
        {'brand': 'BrandY'},
        {'brand': None},
        {'brand': ''},
        {'brand': 'BRANDY'},
        {'brand': 'brandy'},
        {'brand': '  '},
        {'brand': 'BrandZ'},
    ]

@pytest.fixture
def products_with_missing_brand_key():
    return [
        {'name': 'Product1'},
        {'brand': 'BrandM'},
        {},
        {'brand': None},
        {'brand': 'brandm'},
    ]

@pytest.fixture
def products_with_leading_trailing_spaces():
    return [
        {'brand': '  BrandN'},
        {'brand': 'BrandN  '},
        {'brand': '  brandn  '},
        {'brand': 'BRANDN'},
    ]

class TestGetAllBrands:
    def test_returns_unique_brands_sorted(self, products_with_valid_brands):
        # Arrange
        products = products_with_valid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        products = products_with_invalid_brands
        result = get_all_brands(products)
        assert result == []

    def test_deduplicates_and_normalizes_case(self, products_with_duplicates_and_case_variants):
        products = products_with_duplicates_and_case_variants
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_mixed_valid_and_invalid_brands(self, products_with_mixed_valid_and_invalid):
        products = products_with_mixed_valid_and_invalid
        result = get_all_brands(products)
        assert result == ['Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy', 'Brandy
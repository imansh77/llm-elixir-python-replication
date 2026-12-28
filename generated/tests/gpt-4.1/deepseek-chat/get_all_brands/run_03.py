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
        {'brand': 'Brandx '},
        {'brand': '  brandx'},
        {'brand': 'BrandY'},
        {'brand': 'BRANDY'},
        {'brand': None},
        {'brand': ''},
    ]

@pytest.fixture
def products_with_missing_brand_key():
    return [
        {'name': 'Product1'},
        {'brand': 'BrandZ'},
        {},
        {'brand': None},
    ]

@pytest.fixture
def products_with_mixed_content():
    return [
        {'brand': 'BrandA'},
        {'brand': 'branda'},
        {'brand': 'BRANDA'},
        {'brand': 'BrandB'},
        {'brand': ''},
        {'brand': None},
        {'brand': '  '},
        {'brand': 'BrandC'},
        {'brand': 'brandc '},
        {'brand': 'BRANDC'},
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
        # Arrange
        products = products_with_invalid_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_deduplicates_and_normalizes_case(self, products_with_duplicates_and_case_variants):
        # Arrange
        products = products_with_duplicates_and_case_variants
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx', 'Brandy']

    def test_handles_missing_brand_key(self, products_with_missing_brand_key):
        # Arrange
        products = products_with_missing_brand_key
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandz']

    def test_empty_input_returns_empty_list(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_mixed_content(self, products_with_mixed_content):
        # Arrange
        products = products_with_mixed_content
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_brand_with_leading_and_trailing_spaces(self):
        # Arrange
        products = [
            {'brand': '  BrandA  '},
            {'brand': 'branda'},
            {'brand': '  BRANDA'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_brand_with_non_string_type(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandA'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_all_brands_none_or_empty(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_multiple_brands_with_similar_names(self):
        # Arrange
        products = [
            {'brand': 'Brand'},
            {'brand': 'brand'},
            {'brand': 'Brand '},
            {'brand': 'BRAND'},
            {'brand': 'BrandX'},
            {'brand': 'brandx'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand', 'Brandx']
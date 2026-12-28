# test_get_all_brands.py

import pytest
from implementation import get_all_brands

@pytest.fixture
def products_with_various_brands():
    return [
        {'brand': 'BrandA'},
        {'brand': 'BrandB'},
        {'brand': 'BrandC'},
        {'brand': 'BrandA'},  # duplicate
        {'brand': 'branda'},  # duplicate, different case
        {'brand': '  brandb  '},  # duplicate, whitespace
        {'brand': None},
        {'brand': ''},
        {'brand': ' '},
        {'brand': 'BRANDC'},  # duplicate, uppercase
        {'brand': 'BrandD'},
    ]

class TestGetAllBrands:
    def test_returns_unique_normalized_brands(self, products_with_various_brands):
        # Arrange
        products = products_with_various_brands
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc', 'Brandd']

    def test_empty_input_returns_empty_list(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_all_invalid_brands_returns_empty_list(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': None},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'BrandX'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'brandx'},
            {'brand': '  BRANDX  '},
            {'brand': 'BrandY'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx', 'Brandy']

    def test_brands_with_leading_and_trailing_whitespace(self):
        # Arrange
        products = [
            {'brand': '  BrandZ'},
            {'brand': 'BrandZ  '},
            {'brand': '  brandz  '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandz']

    def test_brands_with_various_cases(self):
        # Arrange
        products = [
            {'brand': 'brandA'},
            {'brand': 'BRANDA'},
            {'brand': 'Branda'},
            {'brand': 'bRaNdA'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_brand_key_missing(self):
        # Arrange
        products = [
            {'name': 'Product1'},
            {'brand': 'BrandE'},
            {},
            {'brand': None},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brande']

    def test_brand_is_not_string(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': ['BrandF']},
            {'brand': {'name': 'BrandF'}},
            {'brand': 'BrandF'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandf']

    def test_multiple_unique_brands(self):
        # Arrange
        products = [
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
            {'brand': 'Gamma'},
            {'brand': 'alpha'},
            {'brand': 'BETA'},
            {'brand': 'gamma'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Alpha', 'Beta', 'Gamma']

    def test_order_preserved_first_occurrence(self):
        # Arrange
        products = [
            {'brand': 'delta'},
            {'brand': 'Epsilon'},
            {'brand': 'DELTA'},
            {'brand': 'epsilon'},
            {'brand': 'Zeta'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Delta', 'Epsilon', 'Zeta']

    def test_brand_with_internal_whitespace(self):
        # Arrange
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': '  BRAND NAME  '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand name']

    def test_brand_with_only_whitespace(self):
        # Arrange
        products = [
            {'brand': '   '},
            {'brand': '\t'},
            {'brand': '\n'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_brand_with_mixed_valid_and_invalid_types(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': 'ValidBrand'},
            {'brand': 0},
            {'brand': False},
            {'brand': 'validbrand'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Validbrand']
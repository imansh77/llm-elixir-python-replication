# test_get_all_brands.py

import pytest
from implementation import get_all_brands

class TestGetAllBrands:
    def test_empty_input_returns_empty_list(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_all_none_and_empty_brands_returns_empty_list(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': None}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_single_valid_brand(self):
        # Arrange
        products = [{'brand': 'BrandX'}]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx']

    def test_multiple_unique_brands(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_duplicate_brands_case_insensitive(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrandA '},
            {'brand': '  branda'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': '  '},
            {'brand': 'BrandA'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert sorted(result) == ['Branda', 'Brandb']

    def test_brands_with_leading_and_trailing_spaces(self):
        # Arrange
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  BrandB  '},
            {'brand': 'BrandC'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_brands_with_mixed_case_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'brandx'},
            {'brand': 'BRANDX'},
            {'brand': 'BrandX '},
            {'brand': '  bRaNdX'},
            {'brand': 'BrandY'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert sorted(result) == ['Brandx', 'Brandy']

    def test_brand_key_missing_in_some_products(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': 'BrandB'},
            {'other_key': 'value'},
            {'brand': None}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert sorted(result) == ['Branda', 'Brandb']

    def test_all_invalid_brands(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {},
            {'other_key': 'value'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_brand_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand!@#'},
            {'brand': 'Brand!@#'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert sorted(result) == ['Brand!@#', 'Brand123']

    def test_output_is_capitalized(self):
        # Arrange
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'aPpLe'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Apple']

    def test_output_order_is_not_specified(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        # Order is not guaranteed, so sort for comparison
        assert sorted(result) == ['Branda', 'Brandb', 'Brandc']

    def test_brand_with_internal_spaces(self):
        # Arrange
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand name']

    def test_brand_with_only_spaces_is_ignored(self):
        # Arrange
        products = [
            {'brand': '   '},
            {'brand': '    '}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []
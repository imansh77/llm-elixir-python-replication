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
            {'brand': None},
            {'brand': ''},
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
            {'brand': 'BrandC'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_duplicate_brands_case_insensitive(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrandA '},
            {'brand': ' brandA'},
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
            {'brand': ' '},
            {'brand': 'BrandA'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb']

    def test_brands_with_leading_and_trailing_whitespace(self):
        # Arrange
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '},
            {'brand': '\tBrandA\n'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_brands_with_mixed_case_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'BrandX'},
            {'brand': 'brandx'},
            {'brand': 'BRANDX '},
            {'brand': ' BrandX'},
            {'brand': 'bRaNdX'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx']

    def test_brands_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!'},
            {'brand': 'brand!'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand123', 'Brand!']

    def test_missing_brand_key(self):
        # Arrange
        products = [
            {'name': 'Product1'},
            {'brand': 'BrandA'},
            {},
            {'brand': None},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_brand_value_is_not_string(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': ['BrandA']},
            {'brand': {'name': 'BrandA'}},
            {'brand': 'BrandA'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_multiple_brands_with_varied_cases_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BrandB'},
            {'brand': 'BRANDB'},
            {'brand': 'BrandC'},
            {'brand': 'brandc '},
            {'brand': 'BRANDC'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_order_preserved_first_occurrence(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'branda'},
            {'brand': 'BrandC'},
            {'brand': 'brandb'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_brand_with_only_whitespace(self):
        # Arrange
        products = [
            {'brand': '   '},
            {'brand': '\t\n'},
            {'brand': 'BrandA'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_all_invalid_types_and_missing(self):
        # Arrange
        products = [
            {},
            {'brand': None},
            {'brand': ''},
            {'brand': 0},
            {'brand': []},
            {'brand': {}},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_brand_with_multiple_words(self):
        # Arrange
        products = [
            {'brand': 'multi word brand'},
            {'brand': 'Multi Word Brand'},
            {'brand': 'MULTI WORD BRAND'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Multi word brand']

    def test_brand_with_internal_spaces_and_case(self):
        # Arrange
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': 'BRAND NAME'},
            {'brand': 'Brand name '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand name']
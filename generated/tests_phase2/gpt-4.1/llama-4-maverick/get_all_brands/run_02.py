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
            {'brand': ''},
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
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}
        assert len(result) == 3

    def test_duplicate_brands_case_insensitive(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrAnDa'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_brands_with_whitespace_and_case(self):
        # Arrange
        products = [
            {'brand': '  brandA  '},
            {'brand': 'BRANDA'},
            {'brand': 'Branda '},
            {'brand': '  branda'},
            {'brand': 'BrandB'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}
        assert len(result) == 2

    def test_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': '  '},
            {'brand': 'BRANDA'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}
        assert len(result) == 2

    def test_missing_brand_key_treated_as_empty(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': 'BrandB'},
            {'brand': None}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}
        assert len(result) == 2

    def test_brand_with_only_spaces_is_ignored(self):
        # Arrange
        products = [
            {'brand': '   '},
            {'brand': None},
            {'brand': ''}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_multiple_products_same_brand_varied_spacing_and_case(self):
        # Arrange
        products = [
            {'brand': 'BrandX'},
            {'brand': ' brandx '},
            {'brand': 'BRANDX'},
            {'brand': 'BrAnDx'},
            {'brand': '  BRANDX  '}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx'] or set(result) == {'Brandx'}

    def test_output_is_list_of_strings(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert isinstance(result, list)
        assert all(isinstance(b, str) for b in result)

    def test_output_is_empty_when_no_valid_brands(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {},
            {'brand': '   '}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_brands_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'brand123'},
            {'brand': 'Brand123'},
            {'brand': 'brand!@#'},
            {'brand': 'BRAND!@#'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Brand123', 'Brand!@#'}
        assert len(result) == 2
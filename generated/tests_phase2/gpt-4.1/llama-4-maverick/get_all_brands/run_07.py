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
            {'brand': 'BrandA '}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': '  '},
            {'brand': 'branda'},
            {'brand': 'BRANDB'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}
        assert len(result) == 2

    def test_brands_with_whitespace(self):
        # Arrange
        products = [
            {'brand': '  BrandA  '},
            {'brand': 'BrandA'},
            {'brand': '  branda'},
            {'brand': 'BRANDA  '}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_brands_with_mixed_case_and_spaces(self):
        # Arrange
        products = [
            {'brand': 'BrandX'},
            {'brand': 'brandx '},
            {'brand': ' BRANDX'},
            {'brand': 'BrAnDx'},
            {'brand': 'brandX'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx'] or set(result) == {'Brandx'}

    def test_missing_brand_key_treated_as_empty(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}
        assert len(result) == 2

    def test_multiple_products_same_brand_varied_formatting(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'branda'},
            {'brand': 'BRANDA'},
            {'brand': 'BrandA '},
            {'brand': '  branda  '},
            {'brand': 'BRANDA'},
            {'brand': 'BrandA'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda'] or set(result) == {'Branda'}

    def test_example_from_specification_normal_case(self):
        # Arrange
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Brandname1', 'Brandname2', 'Brandname3'}
        assert len(result) == 3

    def test_example_from_specification_only_invalid(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_example_from_specification_mixed_duplicates_and_blanks(self):
        # Arrange
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandname'] or set(result) == {'Brandname'}

    def test_brand_with_numbers_and_symbols(self):
        # Arrange
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!@#'},
            {'brand': 'BRAND!@#'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Brand123', 'Brand!@#'}
        assert len(result) == 2

    def test_brand_with_only_spaces_is_ignored(self):
        # Arrange
        products = [
            {'brand': '   '},
            {'brand': '  '},
            {'brand': None}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_brand_key_exists_but_value_is_missing(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandA'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda'] or set(result) == {'Branda'}
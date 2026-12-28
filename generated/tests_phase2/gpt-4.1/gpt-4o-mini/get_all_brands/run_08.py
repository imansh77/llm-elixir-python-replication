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
        # Order is not specified, so compare as sets
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}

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

    def test_brands_with_leading_and_trailing_spaces(self):
        # Arrange
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '}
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
            {'brand': 'brandb'},
            {'brand': 'BRANDA'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}

    def test_brand_key_missing(self):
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
        assert set(result) == {'Branda', 'Brandb'}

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
        assert set(result) == {'Brand123', 'Brand!@#'}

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

    def test_example_from_specification_mixed_duplicates_blanks(self):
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

    def test_brand_with_internal_spaces_preserved(self):
        # Arrange
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand name'] or set(result) == {'Brand name'}

    def test_brand_with_mixed_case_and_spaces(self):
        # Arrange
        products = [
            {'brand': '  bRaNdXyZ  '},
            {'brand': 'BRANDxyz'},
            {'brand': 'brandxyz'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandxyz'] or set(result) == {'Brandxyz'}
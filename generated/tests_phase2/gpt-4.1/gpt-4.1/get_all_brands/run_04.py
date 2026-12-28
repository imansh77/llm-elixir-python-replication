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

    def test_brands_with_whitespace_and_case(self):
        # Arrange
        products = [
            {'brand': '  brandX  '},
            {'brand': 'BRANDx'},
            {'brand': 'Brandx'},
            {'brand': '  BRANDX'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brandx']

    def test_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': 'branda'},
            {'brand': ' '},
            {'brand': 'BrandC'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_missing_brand_key(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': 'BrandB'},
            {'other_key': 'value'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda', 'Brandb']

    def test_brand_is_not_string(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandA'},
            {'brand': ['BrandB']},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Branda']

    def test_brands_with_internal_spaces(self):
        # Arrange
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Brand name']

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
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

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
        assert result == ['Brandname']
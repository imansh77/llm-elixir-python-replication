# test_get_all_brands.py

import pytest
from implementation import get_all_brands

class TestGetAllBrands:
    def test_empty_product_list_returns_empty(self):
        # Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_all_none_or_empty_brands_returns_empty(self):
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
        # Order is not guaranteed due to set usage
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

    def test_brands_with_leading_trailing_spaces(self):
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
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}

    def test_missing_brand_key(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {},
            {'brand': None},
            {'other_key': 'value'},
            {'brand': 'BrandB'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Branda', 'Brandb'}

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

    def test_brand_with_multiple_words(self):
        # Arrange
        products = [
            {'brand': 'super brand'},
            {'brand': 'Super Brand'},
            {'brand': 'SUPER BRAND'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        # Only the first word is capitalized due to .capitalize()
        assert result == ['Super brand'] or set(result) == {'Super brand'}

    def test_all_invalid_types_are_ignored(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': 123},
            {'brand': []},
            {'brand': {}},
            {'brand': 'ValidBrand'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Validbrand'] or set(result) == {'Validbrand'}

    def test_order_is_not_guaranteed(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'}
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        # The order is not guaranteed, so compare as sets
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}

    def test_example_from_specification_1(self):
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

    def test_example_from_specification_2(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_example_from_specification_3(self):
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
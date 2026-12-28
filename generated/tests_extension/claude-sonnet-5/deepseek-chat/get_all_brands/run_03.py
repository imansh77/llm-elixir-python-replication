"""
Comprehensive pytest test suite for get_all_brands function.

The implementation under test is expected to live in `implementation.py`
in the same directory as this test file.
"""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic happy-path tests for get_all_brands."""

    def test_normal_case_with_valid_brands(self):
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

    def test_single_product_single_brand(self):
        # Arrange
        products = [{'brand': 'Nike'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_multiple_distinct_brands_returns_sorted(self):
        # Arrange
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Apple', 'Mango', 'Zebra']


class TestGetAllBrandsInvalidValues:
    """Tests covering None, empty strings, and other invalid brand values."""

    def test_only_invalid_or_missing_brands(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_empty_products_list(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_missing_brand_key_entirely(self):
        # Arrange
        products = [
            {'name': 'Product without brand key'},
            {'brand': 'ValidBrand'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Validbrand']

    def test_whitespace_only_brand_is_filtered(self):
        # Arrange
        products = [
            {'brand': '   '},
            {'brand': '\t\n'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_non_string_brand_values_are_filtered(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': ['list', 'brand']},
            {'brand': {'nested': 'dict'}},
            {'brand': 'ValidBrand'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Validbrand']


class TestGetAllBrandsDeduplicationAndNormalization:
    """Tests covering case-insensitivity, deduplication, and normalization."""

    def test_mixed_with_duplicates_and_blanks(self):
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

    def test_case_insensitive_deduplication(self):
        # Arrange
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_brand_with_leading_trailing_whitespace(self):
        # Arrange
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'Adidas'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Adidas']

    def test_capitalization_normalization(self):
        # Arrange
        products = [
            {'brand': 'bRaNdNaMe'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname']

    def test_all_uppercase_normalized_to_capitalized(self):
        # Arrange
        products = [{'brand': 'PUMA'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Puma']

    def test_all_lowercase_normalized_to_capitalized(self):
        # Arrange
        products = [{'brand': 'reebok'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Reebok']

    def test_multiple_words_in_brand_name(self):
        # Arrange
        products = [{'brand': 'UNDER ARMOUR'}]

        # Act
        result = get_all_brands(products)

        # Assert
        # str.capitalize() lowercases everything except the first character
        assert result == ['Under armour']


class TestGetAllBrandsMixedScenarios:
    """Tests combining valid, invalid, and duplicate brand entries."""

    def test_mixed_valid_and_invalid_brands(self):
        # Arrange
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Samsung'},
            {'brand': '   '},
            {'brand': 'sony'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Samsung', 'Sony']

    def test_large_number_of_products_with_duplicates(self):
        # Arrange
        products = [{'brand': 'BrandA'} for _ in range(50)] + \
                   [{'brand': 'BrandB'} for _ in range(50)] + \
                   [{'brand': None} for _ in range(10)]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Branda', 'Brandb']

    def test_products_with_extra_keys(self):
        # Arrange
        products = [
            {'brand': 'Lenovo', 'price': 999, 'category': 'Laptop'},
            {'brand': 'Dell', 'price': 1200, 'category': 'Laptop'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Dell', 'Lenovo']

    def test_single_character_brand_names(self):
        # Arrange
        products = [
            {'brand': 'a'},
            {'brand': 'A'},
            {'brand': 'b'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['A', 'B']


class TestGetAllBrandsReturnType:
    """Tests validating the return type and structure of the output."""

    def test_return_type_is_list(self):
        # Arrange
        products = [{'brand': 'TestBrand'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert isinstance(result, list)

    def test_return_empty_list_type(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        # Arrange
        products = [
            {'brand': 'Brand1'},
            {'brand': 'Brand2'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert all(isinstance(brand, str) for brand in result)

    def test_no_duplicate_elements_in_result(self):
        # Arrange
        products = [
            {'brand': 'Duplicate'},
            {'brand': 'duplicate'},
            {'brand': 'DUPLICATE'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert len(result) == len(set(result))
        assert len(result) == 1
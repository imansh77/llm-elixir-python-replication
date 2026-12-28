"""
Comprehensive pytest test cases for get_all_brands function.

The implementation under test is expected to be located in
'implementation.py' in the same directory as this test file.
"""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasicFunctionality:
    """Tests for typical, expected usage scenarios."""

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

    def test_single_product_with_valid_brand(self):
        # Arrange
        products = [{'brand': 'Nike'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_multiple_distinct_brands_returns_sorted_list(self):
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


class TestGetAllBrandsInvalidOrMissingValues:
    """Tests for None, empty string, and missing brand keys."""

    def test_only_none_and_empty_string_brands(self):
        # Arrange
        products = [
            {'brand': None},
            {'brand': ''},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_all_none_brands(self):
        # Arrange
        products = [{'brand': None}, {'brand': None}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_all_empty_string_brands(self):
        # Arrange
        products = [{'brand': ''}, {'brand': ''}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_missing_brand_key(self):
        # Arrange
        products = [{'name': 'Product A'}, {'name': 'Product B'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_mixed_missing_and_valid_brand_keys(self):
        # Arrange
        products = [
            {'name': 'Product A'},
            {'brand': 'Adidas'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Adidas']

    def test_whitespace_only_brand_is_filtered_out(self):
        # Arrange
        products = [{'brand': '   '}, {'brand': 'Puma'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Puma']


class TestGetAllBrandsEmptyInput:
    """Tests for empty input list."""

    def test_empty_products_list(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []


class TestGetAllBrandsDeduplicationAndNormalization:
    """Tests for case-insensitivity, deduplication, and normalization."""

    def test_mixed_case_duplicates_and_blanks(self):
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

    def test_brand_names_normalized_to_capitalized_format(self):
        # Arrange
        products = [
            {'brand': 'ADIDAS'},
            {'brand': 'puma'},
            {'brand': 'nIKe'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Adidas', 'Nike', 'Puma']

    def test_leading_and_trailing_whitespace_stripped(self):
        # Arrange
        products = [
            {'brand': '  Brandname  '},
            {'brand': 'Brandname'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname']

    def test_duplicate_brands_with_different_whitespace_and_case(self):
        # Arrange
        products = [
            {'brand': ' brandname'},
            {'brand': 'BRANDNAME '},
            {'brand': 'BrandName'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname']


class TestGetAllBrandsEdgeCases:
    """Tests for additional and unusual edge cases."""

    def test_brand_with_numbers(self):
        # Arrange
        products = [{'brand': '3M'}, {'brand': '3m'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['3m']

    def test_brand_with_special_characters(self):
        # Arrange
        products = [{'brand': "L'Oreal"}, {'brand': "l'oreal"}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ["L'oreal"]

    def test_single_character_brand_name(self):
        # Arrange
        products = [{'brand': 'a'}, {'brand': 'A'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['A']

    def test_large_number_of_products(self):
        # Arrange
        products = [{'brand': f'Brand{i % 5}'} for i in range(1000)]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brand0', 'Brand1', 'Brand2', 'Brand3', 'Brand4']

    def test_non_string_brand_value_is_ignored(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': True},
            {'brand': ['Nike']},
            {'brand': {'name': 'Nike'}},
            {'brand': 'Nike'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_brand_with_internal_whitespace_preserved(self):
        # Arrange
        products = [{'brand': 'New Balance'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['New balance']

    def test_result_is_list_type(self):
        # Arrange
        products = [{'brand': 'Nike'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert isinstance(result, list)

    def test_result_contains_only_strings(self):
        # Arrange
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert all(isinstance(item, str) for item in result)

    def test_does_not_mutate_input_list(self):
        # Arrange
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        original_products = [dict(p) for p in products]

        # Act
        get_all_brands(products)

        # Assert
        assert products == original_products
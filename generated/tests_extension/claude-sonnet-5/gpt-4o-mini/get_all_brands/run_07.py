"""
Comprehensive pytest test suite for get_all_brands function.

The implementation under test is expected to be in a file named
'implementation.py' located in the same directory as this test file.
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
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_single_product_with_valid_brand(self):
        # Arrange
        products = [{'brand': 'Nike'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_multiple_distinct_brands_no_duplicates(self):
        # Arrange
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert sorted(result) == sorted(['Adidas', 'Puma', 'Reebok'])


class TestGetAllBrandsEmptyOrInvalid:
    """Tests covering empty inputs and invalid brand values."""

    def test_empty_product_list_returns_empty_list(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_all_none_brands_returns_empty_list(self):
        # Arrange
        products = [{'brand': None}, {'brand': None}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_all_empty_string_brands_returns_empty_list(self):
        # Arrange
        products = [{'brand': ''}, {'brand': ''}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_mixed_none_and_empty_string_returns_empty_list(self):
        # Arrange
        products = [{'brand': None}, {'brand': ''}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_whitespace_only_brand_treated_as_invalid(self):
        # Arrange
        products = [{'brand': '   '}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []


class TestGetAllBrandsDeduplication:
    """Tests for case-insensitive deduplication and normalization."""

    def test_duplicate_brands_case_insensitive(self):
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

    def test_lowercase_and_uppercase_are_same_brand(self):
        # Arrange
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_brand_with_leading_trailing_whitespace_dedup(self):
        # Arrange
        products = [
            {'brand': '  Puma'},
            {'brand': 'Puma  '},
            {'brand': '  puma  '},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Puma']

    def test_mixed_case_variations_normalized_to_capitalized(self):
        # Arrange
        products = [
            {'brand': 'aDiDaS'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Adidas']

    def test_multiple_unique_brands_with_some_duplicates(self):
        # Arrange
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'Adidas'},
            {'brand': 'ADIDAS'},
            {'brand': 'Puma'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert sorted(result) == sorted(['Nike', 'Adidas', 'Puma'])


class TestGetAllBrandsMissingKey:
    """Tests for products missing the 'brand' key entirely."""

    def test_product_missing_brand_key(self):
        # Arrange
        products = [{'name': 'Product without brand key'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_mixed_missing_and_present_brand_keys(self):
        # Arrange
        products = [
            {'name': 'No brand here'},
            {'brand': 'Sony'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Sony']


class TestGetAllBrandsNonStringValues:
    """Tests for non-string brand values that should be filtered out."""

    def test_integer_brand_value_filtered_out(self):
        # Arrange
        products = [{'brand': 123}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_float_brand_value_filtered_out(self):
        # Arrange
        products = [{'brand': 12.5}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_list_brand_value_filtered_out(self):
        # Arrange
        products = [{'brand': ['Nike']}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_dict_brand_value_filtered_out(self):
        # Arrange
        products = [{'brand': {'name': 'Nike'}}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_boolean_brand_value_filtered_out(self):
        # Arrange
        products = [{'brand': True}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_mixed_valid_and_invalid_type_brands(self):
        # Arrange
        products = [
            {'brand': 'Nike'},
            {'brand': 123},
            {'brand': None},
            {'brand': ['invalid']},
            {'brand': 'Adidas'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert sorted(result) == sorted(['Nike', 'Adidas'])


class TestGetAllBrandsOutputFormat:
    """Tests verifying output format and type."""

    def test_result_is_a_list(self):
        # Arrange
        products = [{'brand': 'Nike'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert isinstance(result, list)

    def test_result_elements_are_strings(self):
        # Arrange
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert all(isinstance(brand, str) for brand in result)

    def test_result_contains_no_duplicates(self):
        # Arrange
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert len(result) == len(set(result))

    def test_capitalization_format(self):
        # Arrange
        products = [{'brand': 'nIKE'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']


class TestGetAllBrandsSpecialCharacters:
    """Tests for brands containing special characters or numbers."""

    def test_brand_with_numbers(self):
        # Arrange
        products = [{'brand': 'brand123'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brand123']

    def test_brand_with_hyphen(self):
        # Arrange
        products = [{'brand': 'coca-cola'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Coca-cola']

    def test_brand_with_special_symbols(self):
        # Arrange
        products = [{'brand': "levi's"}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ["Levi's"]

    def test_single_character_brand(self):
        # Arrange
        products = [{'brand': 'x'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['X']


class TestGetAllBrandsLargeInput:
    """Tests with a larger number of products for scalability sanity check."""

    def test_large_number_of_duplicate_brands(self):
        # Arrange
        products = [{'brand': 'Nike'} for _ in range(1000)]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']

    def test_large_number_of_unique_brands(self):
        # Arrange
        products = [{'brand': f'Brand{i}'} for i in range(100)]

        # Act
        result = get_all_brands(products)

        # Assert
        assert len(result) == 100
        assert sorted(result) == sorted([f'Brand{i}' for i in range(100)])


class TestGetAllBrandsExtraKeys:
    """Tests ensuring extra keys in product dicts don't affect behavior."""

    def test_products_with_additional_unrelated_keys(self):
        # Arrange
        products = [
            {'brand': 'Nike', 'price': 100, 'category': 'shoes'},
            {'brand': 'Adidas', 'price': 200, 'category': 'clothing'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert sorted(result) == sorted(['Nike', 'Adidas'])
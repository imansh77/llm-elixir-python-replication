"""
Comprehensive pytest test suite for get_all_brands function.

The implementation under test is expected to be located in a file named
'implementation.py' in the same directory as this test file.
"""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasicFunctionality:
    """Tests for basic, expected use cases of get_all_brands."""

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


class TestGetAllBrandsEdgeCases:
    """Tests for edge cases and boundary conditions."""

    def test_empty_product_list(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_all_none_brands(self):
        # Arrange
        products = [{'brand': None}, {'brand': None}, {'brand': None}]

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

    def test_single_product_with_valid_brand(self):
        # Arrange
        products = [{'brand': 'SoloBrand'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Solobrand']

    def test_single_product_with_none_brand(self):
        # Arrange
        products = [{'brand': None}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_missing_brand_key_entirely(self):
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
            {'brand': 'ValidBrand'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Validbrand']


class TestGetAllBrandsCaseInsensitivity:
    """Tests to verify case-insensitive deduplication and normalization."""

    def test_same_brand_different_cases(self):
        # Arrange
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
            {'brand': 'bRaNdNaMe'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brandname']

    def test_normalization_capitalizes_correctly(self):
        # Arrange
        products = [{'brand': 'nike'}, {'brand': 'ADIDAS'}, {'brand': 'PuMa'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Adidas', 'Nike', 'Puma']

    def test_case_insensitive_with_whitespace_variation(self):
        # Arrange
        products = [
            {'brand': '  Nike  '},
            {'brand': 'NIKE'},
            {'brand': 'nike '},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Nike']


class TestGetAllBrandsWhitespaceHandling:
    """Tests to verify whitespace trimming behavior."""

    def test_brand_with_leading_trailing_whitespace(self):
        # Arrange
        products = [{'brand': '   SpacedBrand   '}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Spacedbrand']

    def test_brand_with_only_whitespace_is_filtered_out(self):
        # Arrange
        products = [{'brand': '   '}, {'brand': '\t'}, {'brand': '\n'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_brand_with_internal_whitespace_preserved(self):
        # Arrange
        products = [{'brand': 'Brand Name'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Brand name']


class TestGetAllBrandsSortingAndUniqueness:
    """Tests for output ordering and uniqueness guarantees."""

    def test_result_is_sorted_alphabetically(self):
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

    def test_no_duplicates_in_result(self):
        # Arrange
        products = [
            {'brand': 'Duplicate'},
            {'brand': 'Duplicate'},
            {'brand': 'Duplicate'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Duplicate']
        assert len(result) == len(set(result))

    def test_result_contains_only_unique_normalized_brands(self):
        # Arrange
        products = [
            {'brand': 'apple'},
            {'brand': 'Apple'},
            {'brand': 'APPLE'},
            {'brand': 'banana'},
            {'brand': 'Banana'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Apple', 'Banana']


class TestGetAllBrandsNonStringBrandValues:
    """Tests to verify robustness against unexpected non-string brand types."""

    def test_brand_as_integer_is_filtered_out(self):
        # Arrange
        products = [{'brand': 123}, {'brand': 'ValidBrand'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Validbrand']

    def test_brand_as_float_is_filtered_out(self):
        # Arrange
        products = [{'brand': 12.34}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_brand_as_list_is_filtered_out(self):
        # Arrange
        products = [{'brand': ['Nike']}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_brand_as_dict_is_filtered_out(self):
        # Arrange
        products = [{'brand': {'name': 'Nike'}}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []

    def test_brand_as_boolean_is_filtered_out(self):
        # Arrange
        products = [{'brand': True}, {'brand': False}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == []


class TestGetAllBrandsLargeAndMixedInputs:
    """Tests with larger or more complex mixed datasets."""

    def test_large_number_of_products_with_repeats(self):
        # Arrange
        products = [{'brand': 'Brand' + str(i % 5)} for i in range(100)]

        # Act
        result = get_all_brands(products)

        # Assert
        expected = sorted({'Brand' + str(i) for i in range(5)})
        assert result == expected

    def test_mixed_valid_invalid_and_case_variants(self):
        # Arrange
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'sony'},
            {'brand': 'SONY'},
            {'brand': 'Samsung'},
            {'brand': '   '},
            {'brand': 'samsung '},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Samsung', 'Sony']

    def test_products_with_additional_unrelated_keys(self):
        # Arrange
        products = [
            {'brand': 'Nike', 'price': 100, 'category': 'Shoes'},
            {'brand': 'Adidas', 'price': 120, 'category': 'Shoes'},
        ]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['Adidas', 'Nike']

    def test_single_character_brand_names(self):
        # Arrange
        products = [{'brand': 'a'}, {'brand': 'B'}, {'brand': 'c'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert result == ['A', 'B', 'C']

    def test_brand_with_numbers_and_letters_mixed(self):
        # Arrange
        products = [{'brand': '3M'}, {'brand': '7up'}]

        # Act
        result = get_all_brands(products)

        # Assert
        # capitalize() lowercases all but the first character
        assert result == ['3m', '7up']


class TestGetAllBrandsReturnType:
    """Tests to ensure the return type and structure are correct."""

    def test_return_type_is_list(self):
        # Arrange
        products = [{'brand': 'Nike'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert isinstance(result, list)

    def test_return_type_is_list_when_empty(self):
        # Arrange
        products = []

        # Act
        result = get_all_brands(products)

        # Assert
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_in_result_are_strings(self):
        # Arrange
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]

        # Act
        result = get_all_brands(products)

        # Assert
        assert all(isinstance(brand, str) for brand in result)
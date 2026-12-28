"""Comprehensive pytest test cases for get_all_brands function."""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsNormalCases:
    """Tests for standard, valid input scenarios."""

    def test_normal_case_multiple_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_single_valid_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_preserves_order_of_first_appearance(self):
        products = [
            {'brand': 'Zeta'},
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
        ]
        result = get_all_brands(products)
        assert result == ['Zeta', 'Alpha', 'Beta']


class TestGetAllBrandsInvalidValues:
    """Tests for None, empty strings, and missing brand keys."""

    def test_only_none_and_empty_string(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_empty_input_list(self):
        result = get_all_brands([])
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'Some Product'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_valid_brand_keys(self):
        products = [
            {'name': 'Product without brand'},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsDuplicatesAndCaseInsensitivity:
    """Tests for deduplication logic with case-insensitivity."""

    def test_mixed_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_case_insensitive_deduplication_lower_upper(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_case_insensitive_deduplication_mixed_case(self):
        products = [
            {'brand': 'NiKe'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_first_occurrence_determines_order(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Banana'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Banana']

    def test_duplicate_with_different_whitespace(self):
        products = [
            {'brand': 'Sony'},
            {'brand': ' Sony '},
            {'brand': 'sony  '},
        ]
        result = get_all_brands(products)
        assert result == ['Sony']


class TestGetAllBrandsNormalization:
    """Tests for capitalization normalization logic."""

    def test_all_lowercase_is_capitalized(self):
        products = [{'brand': 'nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_all_uppercase_is_capitalized(self):
        products = [{'brand': 'NIKE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_mixed_case_is_capitalized(self):
        products = [{'brand': 'nIkE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_leading_trailing_whitespace_stripped(self):
        products = [{'brand': '  Puma  '}]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_multiword_brand_capitalization(self):
        products = [{'brand': 'UNDER ARMOUR'}]
        result = get_all_brands(products)
        # str.capitalize() only capitalizes the first letter, lowers the rest
        assert result == ['Under armour']


class TestGetAllBrandsNonStringValues:
    """Tests for non-string brand values that should be filtered out."""

    def test_numeric_brand_value_filtered(self):
        products = [{'brand': 123}]
        result = get_all_brands(products)
        assert result == []

    def test_boolean_brand_value_filtered(self):
        products = [{'brand': True}]
        result = get_all_brands(products)
        assert result == []

    def test_list_brand_value_filtered(self):
        products = [{'brand': ['Nike']}]
        result = get_all_brands(products)
        assert result == []

    def test_dict_brand_value_filtered(self):
        products = [{'brand': {'name': 'Nike'}}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_valid_and_invalid_types(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 123},
            {'brand': None},
            {'brand': True},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas']


class TestGetAllBrandsLargeAndComplexInputs:
    """Tests for larger and more complex scenarios."""

    def test_large_number_of_products_with_duplicates(self):
        products = [{'brand': 'Brand'} for _ in range(1000)]
        result = get_all_brands(products)
        assert result == ['Brand']

    def test_many_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(50)]
        result = get_all_brands(products)
        assert len(result) == 50
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand49'

    def test_products_with_extra_keys(self):
        products = [
            {'brand': 'Nike', 'price': 100, 'category': 'Shoes'},
            {'brand': 'Adidas', 'price': 80, 'category': 'Clothing'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas']

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_with_numbers_and_letters(self):
        products = [{'brand': '3M'}]
        result = get_all_brands(products)
        assert result == ['3m']

    def test_returns_new_list_not_reference(self):
        products = [{'brand': 'Nike'}]
        result1 = get_all_brands(products)
        result2 = get_all_brands(products)
        assert result1 == result2
        assert result1 is not result2


class TestGetAllBrandsReturnType:
    """Tests to verify return type correctness."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_type_is_list_when_empty(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(item, str) for item in result)


class TestGetAllBrandsInputImmutability:
    """Tests to ensure the input list/dicts are not mutated."""

    def test_input_list_not_mutated(self):
        products = [
            {'brand': 'Nike'},
            {'brand': None},
        ]
        original_copy = [dict(p) for p in products]
        get_all_brands(products)
        assert products == original_copy

    def test_input_dict_not_mutated(self):
        product = {'brand': 'Nike'}
        products = [product]
        get_all_brands(products)
        assert product == {'brand': 'Nike'}
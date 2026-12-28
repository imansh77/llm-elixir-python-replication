"""
Comprehensive pytest test suite for get_all_brands function.
Tests the implementation in implementation.py
"""
import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasicFunctionality:
    """Tests for basic, happy-path scenarios."""

    def test_normal_case_with_unique_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_single_product_with_valid_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_result_contains_correct_number_of_items(self):
        products = [
            {'brand': 'Alpha'},
            {'brand': 'Beta'},
            {'brand': 'Gamma'},
        ]
        result = get_all_brands(products)
        assert len(result) == 3


class TestGetAllBrandsEmptyAndInvalidInputs:
    """Tests for edge cases involving empty or invalid data."""

    def test_empty_product_list_returns_empty_list(self):
        assert get_all_brands([]) == []

    def test_all_none_brands_returns_empty_list(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_all_empty_string_brands_returns_empty_list(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_string_returns_empty_list(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_missing_brand_key_returns_empty_list(self):
        products = [{}, {}]
        assert get_all_brands(products) == []

    def test_missing_brand_key_mixed_with_valid_brand(self):
        products = [{}, {'brand': 'Sony'}]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_whitespace_only_brand_is_filtered_out(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_whitespace_only_mixed_with_valid_brand(self):
        products = [{'brand': '   '}, {'brand': 'Apple'}]
        result = get_all_brands(products)
        assert result == ['Apple']


class TestGetAllBrandsDeduplication:
    """Tests for deduplication and case-insensitivity behavior."""

    def test_duplicate_brands_case_insensitive(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_duplicate_brands_all_lowercase_and_uppercase(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_duplicates_with_leading_trailing_whitespace(self):
        products = [
            {'brand': '  Adidas'},
            {'brand': 'Adidas  '},
            {'brand': '  adidas  '},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_multiple_distinct_brands_with_duplicates(self):
        products = [
            {'brand': 'Sony'},
            {'brand': 'sony'},
            {'brand': 'Samsung'},
            {'brand': 'SAMSUNG'},
            {'brand': 'LG'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Sony', 'Samsung', 'Lg'])


class TestGetAllBrandsNormalization:
    """Tests for brand name normalization to capitalized format."""

    def test_all_uppercase_brand_normalized(self):
        products = [{'brand': 'BRANDNAME'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_all_lowercase_brand_normalized(self):
        products = [{'brand': 'brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_mixed_case_brand_normalized(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_with_surrounding_whitespace_normalized(self):
        products = [{'brand': '  brandname  '}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_multi_word_brand_capitalization(self):
        products = [{'brand': 'new balance'}]
        result = get_all_brands(products)
        # capitalize() lowercases the rest, including subsequent words
        assert result == ['New balance']


class TestGetAllBrandsReturnType:
    """Tests to validate the type and structure of the returned value."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_no_duplicate_elements_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))


class TestGetAllBrandsNonStringBrandValues:
    """Tests for handling of unexpected non-string brand values."""

    def test_integer_brand_value_is_filtered_out(self):
        products = [{'brand': 123}]
        assert get_all_brands(products) == []

    def test_float_brand_value_is_filtered_out(self):
        products = [{'brand': 12.5}]
        assert get_all_brands(products) == []

    def test_boolean_brand_value_is_filtered_out(self):
        products = [{'brand': True}, {'brand': False}]
        assert get_all_brands(products) == []

    def test_list_brand_value_is_filtered_out(self):
        products = [{'brand': ['Nike']}]
        assert get_all_brands(products) == []

    def test_dict_brand_value_is_filtered_out(self):
        products = [{'brand': {'name': 'Nike'}}]
        assert get_all_brands(products) == []

    def test_non_string_mixed_with_valid_brand(self):
        products = [{'brand': 123}, {'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']


class TestGetAllBrandsLargeAndMiscellaneousInputs:
    """Additional tests for larger datasets and miscellaneous scenarios."""

    def test_large_number_of_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert sorted(result) == sorted([f'Brand{i}' for i in range(100)])

    def test_large_number_of_duplicate_brands(self):
        products = [{'brand': 'Nike'} for _ in range(50)]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_single_character_brand_name(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_with_numbers_and_letters(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_special_characters(self):
        products = [{'brand': "O'Neill"}]
        result = get_all_brands(products)
        assert result == ["O'neill"]

    def test_products_with_extra_keys_ignored(self):
        products = [
            {'brand': 'Nike', 'price': 100, 'category': 'Shoes'},
            {'brand': 'Adidas', 'price': 200, 'category': 'Shoes'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas'])

    def test_all_products_missing_brand_key_and_some_present(self):
        products = [
            {'name': 'Product A'},
            {'brand': 'Puma'},
            {'name': 'Product B'},
        ]
        result = get_all_brands(products)
        assert result == ['Puma']
"""
Comprehensive pytest test cases for get_all_brands function.
"""
import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Tests for basic/normal functionality."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_single_product_single_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Puma', 'Reebok']


class TestGetAllBrandsEdgeCases:
    """Tests for edge cases as specified."""

    def test_empty_input_list(self):
        result = get_all_brands([])
        assert result == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_none_and_empty_brands(self):
        products = [{'brand': None}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_with_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']


class TestGetAllBrandsDeduplication:
    """Tests focusing on deduplication logic."""

    def test_case_insensitive_duplicates(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_duplicates_with_whitespace(self):
        products = [
            {'brand': 'Puma'},
            {'brand': ' Puma'},
            {'brand': 'Puma '},
            {'brand': '  Puma  '},
        ]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_duplicates_case_and_whitespace_combined(self):
        products = [
            {'brand': ' pUmA '},
            {'brand': 'PUMA'},
            {'brand': 'puma'},
        ]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_multiple_unique_brands_with_some_duplicates(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'Adidas'},
            {'brand': 'ADIDAS'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Nike', 'Puma']


class TestGetAllBrandsNormalization:
    """Tests for brand name normalization (capitalization)."""

    def test_all_lowercase_normalized(self):
        products = [{'brand': 'brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_all_uppercase_normalized(self):
        products = [{'brand': 'BRANDNAME'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_mixed_case_normalized(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_leading_trailing_whitespace_stripped(self):
        products = [{'brand': '   brandname   '}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_multi_word_brand_capitalization(self):
        # capitalize() only capitalizes the first letter, rest is lowercased
        products = [{'brand': 'NEW BALANCE'}]
        result = get_all_brands(products)
        assert result == ['New balance']


class TestGetAllBrandsMissingKeys:
    """Tests for products missing the 'brand' key."""

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_present_brand_keys(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Nike'},
            {'name': 'Product2', 'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']


class TestGetAllBrandsInvalidTypes:
    """Tests for non-string brand values (defensive testing)."""

    def test_numeric_brand_value_filtered_out(self):
        products = [{'brand': 123}, {'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_list_brand_value_filtered_out(self):
        products = [{'brand': ['Nike']}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_dict_brand_value_filtered_out(self):
        products = [{'brand': {'name': 'Nike'}}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_boolean_brand_value_filtered_out(self):
        products = [{'brand': True}, {'brand': False}, {'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_whitespace_only_brand_filtered_out(self):
        products = [{'brand': '   '}, {'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']


class TestGetAllBrandsReturnType:
    """Tests validating the return type and sorting order."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_empty_result_is_list(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_result_is_sorted_alphabetically(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Mango', 'Zebra']

    def test_all_elements_are_strings(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)


class TestGetAllBrandsLargeInput:
    """Tests for scalability with larger input."""

    def test_large_number_of_duplicate_brands(self):
        products = [{'brand': 'Nike'} for _ in range(1000)]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_large_number_of_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert len(result) == len(set(result))


class TestGetAllBrandsSingleCharacter:
    """Tests for single character brand names."""

    def test_single_character_brand(self):
        products = [{'brand': 'a'}, {'brand': 'A'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_single_character_different_brands(self):
        products = [{'brand': 'a'}, {'brand': 'b'}, {'brand': 'c'}]
        result = get_all_brands(products)
        assert result == ['A', 'B', 'C']
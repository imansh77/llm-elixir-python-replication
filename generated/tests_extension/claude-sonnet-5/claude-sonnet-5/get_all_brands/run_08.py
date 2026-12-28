"""Comprehensive pytest test cases for get_all_brands implementation."""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic functionality tests for get_all_brands."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_only_invalid_or_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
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


class TestGetAllBrandsEdgeCases:
    """Edge case tests for get_all_brands."""

    def test_empty_product_list(self):
        assert get_all_brands([]) == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_single_valid_brand(self):
        products = [{'brand': 'Solo'}]
        assert get_all_brands(products) == ['Solo']

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'brand': 'Valid'}]
        assert get_all_brands(products) == ['Valid']

    def test_whitespace_only_brand(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_brand_with_leading_trailing_whitespace(self):
        products = [{'brand': '  Nike  '}]
        assert get_all_brands(products) == ['Nike']


class TestGetAllBrandsCaseInsensitivity:
    """Tests for case-insensitive deduplication and normalization."""

    def test_case_insensitive_duplicates(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_uppercase_brand_normalized(self):
        products = [{'brand': 'ADIDAS'}]
        assert get_all_brands(products) == ['Adidas']

    def test_lowercase_brand_normalized(self):
        products = [{'brand': 'puma'}]
        assert get_all_brands(products) == ['Puma']

    def test_mixed_case_brand_normalized(self):
        products = [{'brand': 'rEeBOk'}]
        assert get_all_brands(products) == ['Reebok']

    def test_first_occurrence_order_preserved_with_case_variants(self):
        products = [
            {'brand': 'Sony'},
            {'brand': 'sony'},
            {'brand': 'Panasonic'},
            {'brand': 'PANASONIC'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony', 'Panasonic']


class TestGetAllBrandsInvalidTypes:
    """Tests for handling non-string brand values gracefully."""

    def test_integer_brand_value_ignored(self):
        products = [{'brand': 123}, {'brand': 'Valid'}]
        assert get_all_brands(products) == ['Valid']

    def test_float_brand_value_ignored(self):
        products = [{'brand': 1.23}, {'brand': 'Valid'}]
        assert get_all_brands(products) == ['Valid']

    def test_list_brand_value_ignored(self):
        products = [{'brand': ['Nike']}, {'brand': 'Valid'}]
        assert get_all_brands(products) == ['Valid']

    def test_dict_brand_value_ignored(self):
        products = [{'brand': {'name': 'Nike'}}, {'brand': 'Valid'}]
        assert get_all_brands(products) == ['Valid']

    def test_boolean_brand_value_ignored(self):
        products = [{'brand': True}, {'brand': False}, {'brand': 'Valid'}]
        assert get_all_brands(products) == ['Valid']

    def test_all_non_string_types_result_in_empty(self):
        products = [{'brand': 123}, {'brand': None}, {'brand': []}]
        assert get_all_brands(products) == []


class TestGetAllBrandsOrdering:
    """Tests verifying order of first appearance is preserved."""

    def test_order_preserved_no_duplicates(self):
        products = [
            {'brand': 'Zara'},
            {'brand': 'Gucci'},
            {'brand': 'Prada'},
        ]
        result = get_all_brands(products)
        assert result == ['Zara', 'Gucci', 'Prada']

    def test_order_preserved_with_duplicates_interspersed(self):
        products = [
            {'brand': 'Apple'},
            {'brand': 'Samsung'},
            {'brand': 'apple'},
            {'brand': 'Google'},
            {'brand': 'SAMSUNG'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Samsung', 'Google']


class TestGetAllBrandsLargeAndSpecialInputs:
    """Tests for larger datasets and special string content."""

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i % 5}'} for i in range(100)]
        result = get_all_brands(products)
        assert result == ['Brand0', 'Brand1', 'Brand2', 'Brand3', 'Brand4']

    def test_brand_with_numbers(self):
        products = [{'brand': '3m'}, {'brand': '3M'}]
        result = get_all_brands(products)
        assert result == ['3m']

    def test_brand_with_special_characters(self):
        products = [{'brand': "levi's"}, {'brand': "LEVI'S"}]
        result = get_all_brands(products)
        assert result == ["Levi's"]

    def test_single_character_brand(self):
        products = [{'brand': 'a'}, {'brand': 'A'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_brand_with_internal_whitespace(self):
        products = [{'brand': 'New Balance'}]
        result = get_all_brands(products)
        assert result == ['New balance']

    def test_multiple_products_same_brand_different_whitespace(self):
        products = [
            {'brand': 'Puma'},
            {'brand': ' Puma'},
            {'brand': 'Puma '},
            {'brand': ' Puma '},
        ]
        result = get_all_brands(products)
        assert result == ['Puma']


class TestGetAllBrandsReturnType:
    """Tests verifying the return type and structure."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_empty_list_type(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_no_duplicate_elements_in_result(self):
        products = [{'brand': 'Nike'}, {'brand': 'nike'}, {'brand': 'NIKE'}]
        result = get_all_brands(products)
        assert len(result) == len(set(result))
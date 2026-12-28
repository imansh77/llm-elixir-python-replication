"""Comprehensive pytest test cases for get_all_brands function."""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasicFunctionality:
    """Tests for basic, expected behavior of get_all_brands."""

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
    """Tests for edge cases involving empty inputs and invalid values."""

    def test_empty_products_list(self):
        result = get_all_brands([])
        assert result == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product A'}, {'name': 'Product B'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_present_brand_keys(self):
        products = [
            {'brand': 'Nike'},
            {'name': 'No brand key here'},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_whitespace_only_brand(self):
        products = [{'brand': '   '}, {'brand': '\t'}, {'brand': '\n'}]
        result = get_all_brands(products)
        assert result == []

    def test_single_valid_brand(self):
        products = [{'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert result == ['Adidas']


class TestGetAllBrandsCaseInsensitivity:
    """Tests to ensure brand names are normalized and case-insensitive."""

    def test_case_insensitive_duplicates(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_capitalization_normalization(self):
        products = [{'brand': 'ADIDAS'}]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_mixed_case_with_whitespace(self):
        products = [{'brand': '  pUMA  '}]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_multiple_distinct_brands_with_case_variations(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'ADIDAS'},
            {'brand': 'Puma'},
            {'brand': 'NIKE'},
            {'brand': 'adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas', 'Puma']


class TestGetAllBrandsOrderPreservation:
    """Tests to ensure brands maintain order of first appearance."""

    def test_order_preserved_with_duplicates(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'zebra'},
            {'brand': 'Mango'},
            {'brand': 'apple'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Apple', 'Mango']

    def test_first_occurrence_capitalization_used(self):
        products = [
            {'brand': 'nIKE'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']


class TestGetAllBrandsTypeHandling:
    """Tests for handling of non-string brand values."""

    def test_non_string_brand_values_ignored(self):
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': ['Nike']},
            {'brand': {'name': 'Nike'}},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_valid_and_invalid_types(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 123},
            {'brand': None},
            {'brand': 'Adidas'},
            {'brand': []},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas']


class TestGetAllBrandsMultiWordBrands:
    """Tests for multi-word brand names to check capitalize behavior."""

    def test_multi_word_brand_capitalization(self):
        products = [{'brand': 'new balance'}]
        result = get_all_brands(products)
        # str.capitalize() lowers the rest of the string
        assert result == ['New balance']

    def test_multi_word_brand_all_caps(self):
        products = [{'brand': 'NEW BALANCE'}]
        result = get_all_brands(products)
        assert result == ['New balance']


class TestGetAllBrandsLargeInput:
    """Tests for scalability and correctness with larger datasets."""

    def test_large_number_of_products_with_duplicates(self):
        products = [{'brand': 'Brand'} for _ in range(1000)]
        result = get_all_brands(products)
        assert result == ['Brand']

    def test_large_number_of_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand99'


class TestGetAllBrandsReturnType:
    """Tests to validate the return type and structure of the output."""

    def test_return_type_is_list(self):
        result = get_all_brands([{'brand': 'Nike'}])
        assert isinstance(result, list)

    def test_empty_input_returns_list_not_none(self):
        result = get_all_brands([])
        assert result is not None
        assert isinstance(result, list)

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)
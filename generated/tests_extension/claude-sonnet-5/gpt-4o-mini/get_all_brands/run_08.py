"""
Tests for get_all_brands function.

The implementation under test is expected to be located in
'implementation.py' in the same directory as this test file.
"""
import pytest

from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic happy-path tests."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_single_product_single_brand(self):
        products = [{'brand': 'Nike'}]
        assert get_all_brands(products) == ['Nike']

    def test_multiple_distinct_brands(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas', 'Puma'])


class TestGetAllBrandsInvalidValues:
    """Tests involving None, empty strings, or missing keys."""

    def test_only_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_only_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_string(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product A'}, {'name': 'Product B'}]
        assert get_all_brands(products) == []

    def test_whitespace_only_brand(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []

    def test_mixed_valid_and_missing_keys(self):
        products = [
            {'brand': 'Sony'},
            {'name': 'No brand key here'},
            {'brand': None},
        ]
        assert get_all_brands(products) == ['Sony']


class TestGetAllBrandsDeduplication:
    """Tests for case-insensitive deduplication and normalization."""

    def test_duplicate_brands_same_case(self):
        products = [{'brand': 'Brandname'}, {'brand': 'Brandname'}]
        assert get_all_brands(products) == ['Brandname']

    def test_duplicate_brands_different_case(self):
        products = [{'brand': 'brandname'}, {'brand': 'BRANDNAME'}, {'brand': 'Brandname'}]
        assert get_all_brands(products) == ['Brandname']

    def test_duplicate_brands_with_whitespace(self):
        products = [{'brand': 'Brandname'}, {'brand': ' BrAnDNAme '}]
        assert get_all_brands(products) == ['Brandname']

    def test_mixed_with_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_case_insensitive_dedup_multiple_brands(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Adidas'},
            {'brand': 'adidas'},
            {'brand': 'ADIDAS'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas'])


class TestGetAllBrandsNormalization:
    """Tests ensuring proper capitalization formatting."""

    def test_all_lowercase_normalized(self):
        products = [{'brand': 'brandname'}]
        assert get_all_brands(products) == ['Brandname']

    def test_all_uppercase_normalized(self):
        products = [{'brand': 'BRANDNAME'}]
        assert get_all_brands(products) == ['Brandname']

    def test_mixed_case_normalized(self):
        products = [{'brand': 'bRaNdNaMe'}]
        assert get_all_brands(products) == ['Brandname']

    def test_leading_trailing_whitespace_stripped(self):
        products = [{'brand': '   Brandname   '}]
        assert get_all_brands(products) == ['Brandname']


class TestGetAllBrandsEdgeCases:
    """Edge cases specified in the requirements."""

    def test_empty_product_list(self):
        assert get_all_brands([]) == []

    def test_single_empty_dict(self):
        products = [{}]
        assert get_all_brands(products) == []

    def test_multiple_empty_dicts(self):
        products = [{}, {}, {}]
        assert get_all_brands(products) == []

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 1000
        assert 'Brand0' in result
        assert 'Brand999' in result

    def test_numeric_looking_brand_string(self):
        products = [{'brand': '123brand'}]
        result = get_all_brands(products)
        assert result == ['123brand']

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        assert get_all_brands(products) == ['X']


class TestGetAllBrandsReturnType:
    """Tests validating return type and structure."""

    def test_returns_list_type(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_returns_empty_list_type_for_no_valid_brands(self):
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert isinstance(result, list)
        assert result == []

    def test_all_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(item, str) for item in result)

    def test_no_duplicate_entries_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))
"""
Comprehensive pytest test suite for get_all_brands function.

The implementation under test is expected to be located in
'implementation.py' in the same directory as this test file.
"""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic happy-path tests for get_all_brands."""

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
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands_preserved(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Adidas', 'Puma', 'Reebok'])
        assert len(result) == 3


class TestGetAllBrandsInvalidValues:
    """Tests covering None, empty strings, and missing keys."""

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
        products = [{'name': 'Product without brand key'}]
        assert get_all_brands(products) == []

    def test_mixed_missing_and_invalid_keys(self):
        products = [
            {'name': 'No brand here'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_whitespace_only_brand_treated_as_invalid(self):
        products = [{'brand': '   '}]
        assert get_all_brands(products) == []


class TestGetAllBrandsEmptyInput:
    """Tests for empty list input."""

    def test_empty_list_returns_empty_list(self):
        assert get_all_brands([]) == []


class TestGetAllBrandsDuplicatesAndCase:
    """Tests covering deduplication and case-insensitivity."""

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

    def test_uppercase_and_lowercase_same_brand(self):
        products = [
            {'brand': 'NIKE'},
            {'brand': 'nike'},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_mixed_case_multiple_brands_deduplicated(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'samsung'},
            {'brand': 'SAMSUNG'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Apple', 'Samsung'])
        assert len(result) == 2

    def test_brand_with_leading_trailing_whitespace(self):
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_brand_capitalization_normalization(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']


class TestGetAllBrandsOutputFormat:
    """Tests verifying output format and types."""

    def test_return_type_is_list(self):
        result = get_all_brands([{'brand': 'Nike'}])
        assert isinstance(result, list)

    def test_all_elements_are_strings(self):
        result = get_all_brands([
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
        ])
        assert all(isinstance(b, str) for b in result)

    def test_no_duplicate_entries_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))

    def test_capitalized_format(self):
        products = [{'brand': 'nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']
        assert result[0][0].isupper()


class TestGetAllBrandsEdgeCases:
    """Additional edge cases for robustness."""

    def test_single_character_brand(self):
        products = [{'brand': 'x'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_with_numbers(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_special_characters(self):
        products = [{'brand': "o'brien"}]
        result = get_all_brands(products)
        assert result == ["O'brien"]

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert 'Brand0' in result
        assert 'Brand99' in result

    def test_many_duplicates_of_same_brand(self):
        products = [{'brand': 'Nike'} for _ in range(50)]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_products_with_additional_keys(self):
        products = [
            {'brand': 'Nike', 'price': 100, 'name': 'Shoe'},
            {'brand': 'Adidas', 'price': 80, 'name': 'Sneaker'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas'])

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'Nike'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Adidas'},
            {'brand': '   '},
            {'name': 'No brand key'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas'])

    def test_brand_with_internal_whitespace_preserved(self):
        products = [{'brand': 'New Balance'}]
        result = get_all_brands(products)
        assert result == ['New balance']

    def test_non_string_brand_values_ignored(self):
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': ['Nike']},
            {'brand': {'name': 'Nike'}},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']


class TestGetAllBrandsFixtures:
    """Tests using pytest fixtures for common data setup."""

    @pytest.fixture
    def sample_products(self):
        return [
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
            {'brand': 'nike'},
            {'brand': None},
            {'brand': ''},
        ]

    def test_sample_products_returns_unique_brands(self, sample_products):
        result = get_all_brands(sample_products)
        assert sorted(result) == sorted(['Nike', 'Adidas'])

    @pytest.fixture
    def empty_products(self):
        return []

    def test_empty_products_fixture(self, empty_products):
        assert get_all_brands(empty_products) == []

    @pytest.fixture
    def all_invalid_products(self):
        return [{'brand': None}, {'brand': ''}, {'brand': '   '}]

    def test_all_invalid_products_fixture(self, all_invalid_products):
        assert get_all_brands(all_invalid_products) == []
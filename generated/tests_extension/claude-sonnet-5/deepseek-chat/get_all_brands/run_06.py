"""
Tests for get_all_brands function.

The implementation under test is expected to be in a file named
'implementation.py' located in the same directory as this test file.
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
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_single_product_single_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands_returns_sorted(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Mango', 'Zebra']


class TestGetAllBrandsInvalidValues:
    """Tests for filtering None/empty/invalid brand values."""

    def test_only_none_brands(self):
        products = [
            {'brand': None},
            {'brand': None},
        ]
        assert get_all_brands(products) == []

    def test_only_empty_string_brands(self):
        products = [
            {'brand': ''},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_mixed_none_and_empty_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_whitespace_only_brand_is_filtered(self):
        products = [
            {'brand': '   '},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product A'},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_all_missing_brand_keys(self):
        products = [
            {'name': 'Product A'},
            {'name': 'Product B'},
        ]
        assert get_all_brands(products) == []


class TestGetAllBrandsEmptyInput:
    """Tests for empty list input."""

    def test_empty_products_list(self):
        assert get_all_brands([]) == []


class TestGetAllBrandsDuplicates:
    """Tests for deduplication logic including case-insensitivity."""

    def test_duplicate_brands_exact_case(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_duplicate_brands_different_case(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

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

    def test_duplicates_with_leading_trailing_whitespace(self):
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
            {'brand': ' NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']


class TestGetAllBrandsNormalization:
    """Tests for brand name normalization/capitalization."""

    def test_lowercase_brand_is_capitalized(self):
        products = [{'brand': 'nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_uppercase_brand_is_capitalized(self):
        products = [{'brand': 'NIKE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_mixed_case_brand_is_capitalized(self):
        products = [{'brand': 'nIkE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_brand_with_surrounding_whitespace_is_stripped_and_capitalized(self):
        products = [{'brand': '  adidas  '}]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_multiword_brand_capitalization(self):
        products = [{'brand': 'under armour'}]
        result = get_all_brands(products)
        # str.capitalize() only capitalizes the first letter, lowercases rest
        assert result == ['Under armour']


class TestGetAllBrandsTypeHandling:
    """Tests for non-string brand values being ignored/filtered."""

    def test_numeric_brand_is_ignored(self):
        products = [
            {'brand': 123},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_boolean_brand_is_ignored(self):
        products = [
            {'brand': True},
            {'brand': False},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_list_brand_is_ignored(self):
        products = [
            {'brand': ['Nike']},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_dict_brand_is_ignored(self):
        products = [
            {'brand': {'name': 'Nike'}},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_all_non_string_brands_returns_empty(self):
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': True},
        ]
        assert get_all_brands(products) == []


class TestGetAllBrandsLargeInput:
    """Test scalability and correctness with larger datasets."""

    def test_large_number_of_products_with_duplicates(self):
        products = [{'brand': 'Nike'} for _ in range(1000)]
        products += [{'brand': 'Adidas'} for _ in range(500)]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Nike']

    def test_many_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(50)]
        result = get_all_brands(products)
        assert len(result) == 50
        assert result == sorted(result)


class TestGetAllBrandsReturnType:
    """Tests verifying return type properties."""

    def test_return_type_is_list(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)

    def test_no_duplicate_entries_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))
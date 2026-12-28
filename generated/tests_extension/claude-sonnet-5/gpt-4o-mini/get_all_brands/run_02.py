"""
Test module for get_all_brands function.

Tests are based on the specification:
- Returns a unique, filtered list of all valid brand names from a list of products.
- Eliminates duplicates and removes any None or empty string values.
- Normalizes brand names to case-insensitive, capitalized format.
"""

import pytest
from implementation import get_all_brands


class TestGetAllBrandsHappyPath:
    """Tests for normal, expected usage scenarios."""

    def test_normal_case_with_valid_unique_brands(self):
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

    def test_multiple_distinct_brands(self):
        products = [
            {'brand': 'Apple'},
            {'brand': 'Samsung'},
            {'brand': 'Google'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Apple', 'Samsung', 'Google'])


class TestGetAllBrandsEdgeCases:
    """Tests for edge cases as specified."""

    def test_empty_product_list(self):
        result = get_all_brands([])
        assert result == []

    def test_all_brands_none(self):
        products = [
            {'brand': None},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_all_brands_empty_string(self):
        products = [
            {'brand': ''},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_none_and_empty_string(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_valid_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']


class TestGetAllBrandsCaseInsensitivity:
    """Tests focused on case-insensitive deduplication and normalization."""

    def test_lowercase_and_uppercase_same_brand(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_mixed_case_variations(self):
        products = [
            {'brand': 'nIkE'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_capitalization_normalization(self):
        products = [{'brand': 'ADIDAS'}]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_capitalization_normalization_lowercase_input(self):
        products = [{'brand': 'puma'}]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_multiple_case_insensitive_groups(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'adidas'},
            {'brand': 'ADIDAS'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas'])


class TestGetAllBrandsWhitespaceHandling:
    """Tests focused on whitespace trimming behavior."""

    def test_brand_with_leading_trailing_whitespace(self):
        products = [{'brand': '  Brandname  '}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_with_only_whitespace_is_filtered(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_variations_treated_as_duplicate(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': '  Brandname  '},
            {'brand': 'brandname '},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_tab_and_newline_whitespace_filtered(self):
        products = [{'brand': '\t\n'}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsMissingKey:
    """Tests for products dictionaries missing the 'brand' key entirely."""

    def test_product_missing_brand_key(self):
        products = [{'name': 'Product1'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_key_and_valid_brand(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Sony'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony']


class TestGetAllBrandsNonStringBrand:
    """Tests for non-string brand values (should be filtered out)."""

    def test_brand_as_integer(self):
        products = [{'brand': 123}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_as_float(self):
        products = [{'brand': 1.23}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_as_list(self):
        products = [{'brand': ['Nike']}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_as_dict(self):
        products = [{'brand': {'name': 'Nike'}}]
        result = get_all_brands(products)
        assert result == []

    def test_brand_as_boolean(self):
        products = [{'brand': True}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_valid_and_invalid_types(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']


class TestGetAllBrandsReturnType:
    """Tests validating the return type and structure."""

    def test_return_type_is_list(self):
        result = get_all_brands([{'brand': 'Nike'}])
        assert isinstance(result, list)

    def test_all_elements_are_strings(self):
        result = get_all_brands([
            {'brand': 'Nike'},
            {'brand': 'Adidas'},
        ])
        assert all(isinstance(item, str) for item in result)

    def test_empty_list_returns_empty_list_type(self):
        result = get_all_brands([])
        assert isinstance(result, list)
        assert len(result) == 0

    def test_no_duplicate_entries_in_result(self):
        products = [
            {'brand': 'Nike'},
            {'brand': 'nike'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))


class TestGetAllBrandsSingleWordCapitalization:
    """Tests for specific capitalization behavior with multi-word brands."""

    def test_multiword_brand_capitalization(self):
        products = [{'brand': 'new balance'}]
        result = get_all_brands(products)
        # capitalize() lower-cases all but the first letter
        assert result == ['New balance']

    def test_multiword_brand_all_uppercase(self):
        products = [{'brand': 'NEW BALANCE'}]
        result = get_all_brands(products)
        assert result == ['New balance']

    def test_hyphenated_brand_name(self):
        products = [{'brand': 'coca-cola'}]
        result = get_all_brands(products)
        assert result == ['Coca-cola']


class TestGetAllBrandsLargeInput:
    """Tests for scalability with larger inputs."""

    def test_large_number_of_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100

    def test_large_number_of_duplicate_brands(self):
        products = [{'brand': 'SameBrand'} for _ in range(100)]
        result = get_all_brands(products)
        assert result == ['Samebrand']

    def test_large_mixed_input(self):
        products = []
        for i in range(50):
            products.append({'brand': f'Brand{i}'})
        for i in range(50):
            products.append({'brand': None})
        for i in range(50):
            products.append({'brand': ''})
        result = get_all_brands(products)
        assert len(result) == 50
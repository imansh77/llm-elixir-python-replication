"""
Test suite for get_all_brands function.

Tests cover normal cases, edge cases, deduplication, normalization,
and input validation as per the specification.
"""
import pytest
from implementation import get_all_brands


class TestGetAllBrandsNormalCases:
    """Tests for typical, well-formed inputs."""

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

    def test_multiple_distinct_brands_preserves_order(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Puma', 'Reebok']


class TestGetAllBrandsInvalidOrMissingBrands:
    """Tests for None, empty strings, and missing brand keys."""

    def test_only_invalid_or_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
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

    def test_mixed_missing_and_none_brand_keys(self):
        products = [{'brand': None}, {'name': 'No brand key'}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsDuplicatesAndNormalization:
    """Tests for deduplication, case-insensitivity, and normalization."""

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

    def test_case_insensitive_deduplication(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_normalization_to_capitalized_format(self):
        products = [{'brand': 'BRANDNAME'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_normalization_lowercase_input(self):
        products = [{'brand': 'brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_normalization_mixed_case_input(self):
        products = [{'brand': 'bRaNdNaMe'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_whitespace_stripped_before_normalization(self):
        products = [{'brand': '  Nike  '}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_duplicate_with_leading_trailing_whitespace(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': '  adidas  '},
            {'brand': 'ADIDAS'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_first_occurrence_order_preserved_with_duplicates(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'zebra'},
            {'brand': 'APPLE'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Apple']


class TestGetAllBrandsEdgeCases:
    """Tests for empty inputs and unusual data types."""

    def test_empty_products_list(self):
        result = get_all_brands([])
        assert result == []

    def test_non_string_brand_values_are_filtered(self):
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': []},
            {'brand': {}},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mix_of_valid_and_non_string_brands(self):
        products = [
            {'brand': 123},
            {'brand': 'ValidBrand'},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_single_character_brand(self):
        products = [{'brand': 'a'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_brand_with_numbers(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_brand_with_special_characters(self):
        products = [{'brand': "o'brien"}]
        result = get_all_brands(products)
        assert result == ["O'brien"]

    def test_brand_with_internal_whitespace_preserved(self):
        products = [{'brand': 'new balance'}]
        result = get_all_brands(products)
        assert result == ['New balance']

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand99'

    def test_large_number_of_duplicate_products(self):
        products = [{'brand': 'SameBrand'} for _ in range(50)]
        result = get_all_brands(products)
        assert result == ['Samebrand']

    def test_result_is_list_type(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_result_elements_are_strings(self):
        products = [{'brand': 'Nike'}, {'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_products_with_extra_keys(self):
        products = [
            {'brand': 'Nike', 'price': 100, 'name': 'Shoe'},
            {'brand': 'Adidas', 'price': 200, 'name': 'Shirt'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas']

    def test_none_brand_mixed_with_valid_brands(self):
        products = [
            {'brand': 'Nike'},
            {'brand': None},
            {'brand': 'Adidas'},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Nike', 'Adidas']
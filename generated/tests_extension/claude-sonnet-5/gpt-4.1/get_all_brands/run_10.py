"""
Tests for get_all_brands function.

The implementation under test is expected to live in 'implementation.py'
in the same directory as this test file.
"""
import pytest

from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic happy-path tests for get_all_brands."""

    def test_normal_case_with_valid_unique_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_single_product_with_valid_brand(self):
        products = [{'brand': 'Nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_preserves_order_of_first_occurrence(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Apple', 'Mango']


class TestGetAllBrandsInvalidValues:
    """Tests covering None, empty string, and missing brand keys."""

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

    def test_mixed_missing_and_none_and_empty(self):
        products = [{'brand': None}, {'name': 'no brand key'}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}, {'brand': '\t'}, {'brand': '\n'}]
        assert get_all_brands(products) == []


class TestGetAllBrandsDeduplication:
    """Tests for case-insensitive deduplication and normalization."""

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

    def test_all_uppercase_and_lowercase_treated_as_same(self):
        products = [
            {'brand': 'NIKE'},
            {'brand': 'nike'},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_dedup_keeps_first_occurrence_normalization(self):
        products = [
            {'brand': 'nIKe'},
            {'brand': 'NIKE'},
        ]
        result = get_all_brands(products)
        # First occurrence normalized via .capitalize() -> 'Nike'
        assert result == ['Nike']

    def test_multiple_distinct_brands_with_duplicates(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'adidas'},
            {'brand': 'Puma'},
            {'brand': 'PUMA'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Puma', 'Reebok']


class TestGetAllBrandsWhitespaceHandling:
    """Tests for stripping and normalizing whitespace in brand names."""

    def test_brand_with_leading_trailing_whitespace(self):
        products = [{'brand': '  Gucci  '}]
        result = get_all_brands(products)
        assert result == ['Gucci']

    def test_brand_with_internal_whitespace_preserved(self):
        products = [{'brand': '  Louis vuitton  '}]
        result = get_all_brands(products)
        assert result == ['Louis vuitton']

    def test_whitespace_variants_deduplicated(self):
        products = [
            {'brand': 'Chanel'},
            {'brand': '  chanel  '},
            {'brand': 'CHANEL'},
        ]
        result = get_all_brands(products)
        assert result == ['Chanel']


class TestGetAllBrandsNormalization:
    """Tests for capitalization normalization behavior."""

    def test_all_caps_brand_normalized(self):
        products = [{'brand': 'GUCCI'}]
        result = get_all_brands(products)
        assert result == ['Gucci']

    def test_all_lowercase_brand_normalized(self):
        products = [{'brand': 'gucci'}]
        result = get_all_brands(products)
        assert result == ['Gucci']

    def test_mixed_case_brand_normalized(self):
        products = [{'brand': 'gUcCi'}]
        result = get_all_brands(products)
        assert result == ['Gucci']

    def test_brand_with_numbers(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_multi_word_brand_normalization(self):
        products = [{'brand': 'under armour'}]
        result = get_all_brands(products)
        # capitalize() lowercases the rest of the string after first letter
        assert result == ['Under armour']


class TestGetAllBrandsEdgeCases:
    """Edge cases explicitly mentioned in the specification."""

    def test_empty_products_list(self):
        assert get_all_brands([]) == []

    def test_all_none_or_empty_returns_empty_list(self):
        products = [{'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_single_product_no_brand_key(self):
        products = [{}]
        assert get_all_brands(products) == []

    def test_non_string_brand_values_ignored(self):
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': ['list']},
            {'brand': {'nested': 'dict'}},
        ]
        assert get_all_brands(products) == []

    def test_mixed_valid_and_non_string_brands(self):
        products = [
            {'brand': 123},
            {'brand': 'ValidBrand'},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(1000)]
        result = get_all_brands(products)
        assert len(result) == 1000
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand999'

    def test_return_type_is_list(self):
        products = [{'brand': 'Sony'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_elements_are_strings(self):
        products = [{'brand': 'Sony'}, {'brand': 'Panasonic'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_does_not_mutate_input(self):
        products = [{'brand': 'Sony'}, {'brand': 'Panasonic'}]
        original = [dict(p) for p in products]
        get_all_brands(products)
        assert products == original
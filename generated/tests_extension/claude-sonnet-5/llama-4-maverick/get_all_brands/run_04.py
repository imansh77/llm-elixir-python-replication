"""
Comprehensive pytest test suite for get_all_brands function.

Implementation under test is located in implementation.py
"""
import pytest
from implementation import get_all_brands


class TestGetAllBrandsBasicFunctionality:
    """Tests covering standard/happy-path scenarios."""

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

    def test_multiple_products_same_brand_case_variants(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Adidas', 'Puma', 'Reebok'])


class TestGetAllBrandsInvalidOrMissingValues:
    """Tests covering None, empty string, and missing key scenarios."""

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

    def test_mixed_none_and_empty_string(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product without brand key'},
        ]
        assert get_all_brands(products) == []

    def test_mixed_missing_and_none_and_empty(self):
        products = [
            {'name': 'No brand key'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_whitespace_only_brand_treated_as_empty(self):
        products = [
            {'brand': '   '},
        ]
        assert get_all_brands(products) == []


class TestGetAllBrandsDuplicatesAndNormalization:
    """Tests covering deduplication, case-insensitivity, and normalization."""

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

    def test_brand_with_leading_trailing_whitespace(self):
        products = [
            {'brand': '  Sony  '},
        ]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_brand_with_mixed_case_normalized_to_title_case(self):
        products = [
            {'brand': 'sAMSUNG'},
        ]
        result = get_all_brands(products)
        assert result == ['Samsung']

    def test_all_uppercase_brand(self):
        products = [
            {'brand': 'APPLE'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_all_lowercase_brand(self):
        products = [
            {'brand': 'apple'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_duplicate_brands_with_different_whitespace(self):
        products = [
            {'brand': 'LG'},
            {'brand': ' LG '},
            {'brand': 'lg'},
        ]
        result = get_all_brands(products)
        assert result == ['Lg']

    def test_multi_word_brand_title_cased(self):
        products = [
            {'brand': 'hewlett packard'},
        ]
        result = get_all_brands(products)
        assert result == ['Hewlett Packard']


class TestGetAllBrandsEdgeCases:
    """Tests covering edge cases such as empty lists and unusual inputs."""

    def test_empty_product_list(self):
        assert get_all_brands([]) == []

    def test_single_valid_brand_among_invalid(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': 'Toyota'},
        ]
        result = get_all_brands(products)
        assert result == ['Toyota']

    def test_large_number_of_products_with_duplicates(self):
        products = [{'brand': 'Ford'} for _ in range(100)]
        result = get_all_brands(products)
        assert result == ['Ford']

    def test_many_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(50)]
        result = get_all_brands(products)
        assert sorted(result) == sorted([f'Brand{i}' for i in range(50)])

    def test_result_is_list_type(self):
        products = [{'brand': 'Tesla'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_result_contains_only_strings(self):
        products = [
            {'brand': 'Tesla'},
            {'brand': 'Ford'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_no_duplicate_entries_in_result(self):
        products = [
            {'brand': 'BMW'},
            {'brand': 'bmw'},
            {'brand': 'BMW'},
            {'brand': 'Bmw'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))
        assert result == ['Bmw']

    def test_brand_with_numeric_characters(self):
        products = [
            {'brand': '3M'},
        ]
        result = get_all_brands(products)
        assert result == ['3M']

    def test_brand_with_special_characters(self):
        products = [
            {'brand': "L'Oreal"},
        ]
        result = get_all_brands(products)
        assert result == ["L'Oreal"]

    def test_products_with_additional_unrelated_keys(self):
        products = [
            {'brand': 'Canon', 'price': 100, 'category': 'Electronics'},
            {'brand': 'Nikon', 'price': 200, 'category': 'Electronics'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Canon', 'Nikon'])


class TestGetAllBrandsParametrized:
    """Parametrized tests for a broad set of input/output pairs."""

    @pytest.mark.parametrize("products,expected", [
        ([], []),
        ([{'brand': None}], []),
        ([{'brand': ''}], []),
        ([{'brand': 'X'}], ['X']),
        ([{'brand': 'x'}, {'brand': 'X'}], ['X']),
        (
            [{'brand': 'Alpha'}, {'brand': 'Beta'}, {'brand': 'alpha'}],
            ['Alpha', 'Beta']
        ),
    ])
    def test_various_inputs(self, products, expected):
        result = get_all_brands(products)
        assert sorted(result) == sorted(expected)
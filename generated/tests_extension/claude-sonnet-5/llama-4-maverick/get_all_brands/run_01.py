"""
Comprehensive pytest test suite for get_all_brands function.

Note: The implementation returns results as a list built from a set,
which does not guarantee order. Tests that check exact list contents
compare against sorted results or use set comparisons to remain
deterministic and order-independent.
"""
import pytest

from implementation import get_all_brands


class TestGetAllBrandsBasic:
    """Basic happy-path test cases."""

    def test_normal_case_with_valid_brands(self):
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

    def test_returns_list_type(self):
        products = [{'brand': 'Adidas'}]
        result = get_all_brands(products)
        assert isinstance(result, list)


class TestGetAllBrandsInvalidValues:
    """Test cases for None, empty string, and missing brand keys."""

    def test_only_none_and_empty_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []


class TestGetAllBrandsEmptyInput:
    """Edge cases involving empty input lists."""

    def test_empty_product_list(self):
        result = get_all_brands([])
        assert result == []

    def test_empty_list_returns_list_type(self):
        result = get_all_brands([])
        assert isinstance(result, list)


class TestGetAllBrandsDuplicatesAndCaseInsensitivity:
    """Test deduplication and case-insensitivity normalization."""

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

    def test_case_insensitive_duplicates(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_distinct_brands_with_case_variants(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'ADIDAS'},
            {'brand': 'Puma'},
            {'brand': 'NIKE'},
            {'brand': 'adidas'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Nike', 'Adidas', 'Puma'])

    def test_leading_and_trailing_whitespace_stripped(self):
        products = [
            {'brand': '  Reebok  '},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert result == ['Reebok']

    def test_brand_normalized_to_title_case(self):
        products = [{'brand': 'BRANDNAME'}]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_brand_lowercase_normalized_to_title_case(self):
        products = [{'brand': 'brandname'}]
        result = get_all_brands(products)
        assert result == ['Brandname']


class TestGetAllBrandsMultiWordBrands:
    """Test cases for multi-word brand names."""

    def test_multi_word_brand_title_cased(self):
        products = [{'brand': 'under armour'}]
        result = get_all_brands(products)
        assert result == ['Under Armour']

    def test_multi_word_brand_case_insensitive_dedup(self):
        products = [
            {'brand': 'Under Armour'},
            {'brand': 'UNDER ARMOUR'},
            {'brand': 'under armour'},
        ]
        result = get_all_brands(products)
        assert result == ['Under Armour']


class TestGetAllBrandsMixedValidInvalid:
    """Test cases combining valid and invalid brand entries."""

    def test_valid_and_invalid_brands_mixed(self):
        products = [
            {'brand': 'Sony'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Samsung'},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Sony', 'Samsung'])

    def test_missing_and_present_brand_keys(self):
        products = [
            {'name': 'NoBrandProduct'},
            {'brand': 'Lg'},
        ]
        result = get_all_brands(products)
        assert result == ['Lg']

    def test_large_number_of_products_with_duplicates(self):
        products = [{'brand': 'Brandx'} for _ in range(100)]
        products.append({'brand': None})
        products.append({'brand': ''})
        result = get_all_brands(products)
        assert result == ['Brandx']


class TestGetAllBrandsResultProperties:
    """Test general properties of the result that should always hold."""

    def test_no_duplicates_in_result(self):
        products = [
            {'brand': 'Alpha'},
            {'brand': 'alpha'},
            {'brand': 'ALPHA'},
            {'brand': 'Beta'},
            {'brand': 'beta'},
        ]
        result = get_all_brands(products)
        assert len(result) == len(set(result))

    def test_all_results_are_strings(self):
        products = [{'brand': 'Gamma'}, {'brand': 'Delta'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_no_none_or_empty_in_result(self):
        products = [
            {'brand': 'Epsilon'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert None not in result
        assert '' not in result
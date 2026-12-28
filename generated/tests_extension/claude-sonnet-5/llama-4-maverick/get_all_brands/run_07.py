import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Tests for get_all_brands function."""

    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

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

    def test_empty_product_list(self):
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

    def test_case_insensitive_deduplication(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'aPpLe'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_whitespace_stripping(self):
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
            {'brand': ' nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_single_product_with_valid_brand(self):
        products = [{'brand': 'Sony'}]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_single_product_with_none_brand(self):
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_single_product_with_empty_brand(self):
        products = [{'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_multiple_unique_brands_no_duplicates(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Adidas', 'Puma', 'Reebok'])

    def test_brand_with_multiple_words(self):
        products = [
            {'brand': 'coca cola'},
            {'brand': 'COCA COLA'},
        ]
        result = get_all_brands(products)
        assert result == ['Coca Cola']

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'brand': 'Samsung'}]
        result = get_all_brands(products)
        assert result == ['Samsung']

    def test_missing_brand_key_all_products(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_result_contains_only_strings(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
        ]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)

    def test_result_is_list_type(self):
        products = [{'brand': 'BrandX'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_large_number_of_products_with_duplicates(self):
        products = [{'brand': 'BrandZ'} for _ in range(100)]
        result = get_all_brands(products)
        assert result == ['BrandZ']

    def test_mixed_valid_and_invalid_brands_various_cases(self):
        products = [
            {'brand': 'apple'},
            {'brand': None},
            {'brand': 'Samsung'},
            {'brand': ''},
            {'brand': 'SAMSUNG'},
            {'brand': 'Google'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Apple', 'Samsung', 'Google'])

    def test_single_character_brand(self):
        products = [{'brand': 'a'}, {'brand': 'A'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_numeric_string_brand(self):
        products = [{'brand': '123'}]
        result = get_all_brands(products)
        assert result == ['123']

    def test_brand_with_special_characters(self):
        products = [{'brand': "o'brien"}]
        result = get_all_brands(products)
        assert result == ["O'Brien"]

    def test_no_extra_brands_included(self):
        products = [
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert len(result) == 1
        assert result[0] == 'Brandname'
import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Tests for the get_all_brands function."""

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

    def test_empty_input_list(self):
        result = get_all_brands([])
        assert result == []

    def test_case_insensitive_deduplication(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'ApPlE'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_brands_with_whitespace(self):
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
            {'brand': ' NIKE'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_whitespace_only_brand_treated_as_invalid(self):
        products = [
            {'brand': '   '},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_missing_brand_key(self):
        products = [
            {'name': 'ProductWithoutBrandKey'},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_non_string_brand_values_ignored(self):
        products = [
            {'brand': 123},
            {'brand': True},
            {'brand': 12.5},
            {'brand': ['list', 'brand']},
            {'brand': {'nested': 'dict'}},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_result_is_sorted(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple', 'Mango', 'Zebra']

    def test_single_product_valid_brand(self):
        products = [{'brand': 'SingleBrand'}]
        result = get_all_brands(products)
        assert result == ['Singlebrand']

    def test_single_product_invalid_brand(self):
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_capitalization_normalization(self):
        products = [
            {'brand': 'brandNAME'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_all_uppercase_brand(self):
        products = [{'brand': 'NIKE'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_all_lowercase_brand(self):
        products = [{'brand': 'nike'}]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_multiple_words_brand_capitalization(self):
        products = [{'brand': 'new balance'}]
        result = get_all_brands(products)
        # capitalize() only capitalizes first letter, lowercases rest
        assert result == ['New balance']

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i % 5}'} for i in range(100)]
        result = get_all_brands(products)
        assert result == ['Brand0', 'Brand1', 'Brand2', 'Brand3', 'Brand4']

    def test_products_with_extra_keys(self):
        products = [
            {'brand': 'BrandA', 'price': 10, 'name': 'Product1'},
            {'brand': 'BrandB', 'price': 20, 'name': 'Product2'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb']

    def test_return_type_is_list(self):
        products = [{'brand': 'BrandA'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_no_duplicates_in_result(self):
        products = [{'brand': 'Duplicate'} for _ in range(10)]
        result = get_all_brands(products)
        assert result == ['Duplicate']
        assert len(result) == 1

    def test_numeric_string_brand(self):
        products = [{'brand': '123brand'}]
        result = get_all_brands(products)
        assert result == ['123brand']

    def test_brand_with_special_characters(self):
        products = [{'brand': "brand-name's"}]
        result = get_all_brands(products)
        assert result == ["Brand-name's"]

    def test_mixed_valid_invalid_and_duplicates(self):
        products = [
            {'brand': 'Alpha'},
            {'brand': None},
            {'brand': 'beta'},
            {'brand': ''},
            {'brand': 'ALPHA'},
            {'brand': 'Gamma'},
            {'brand': 'BETA'},
        ]
        result = get_all_brands(products)
        assert result == ['Alpha', 'Beta', 'Gamma']
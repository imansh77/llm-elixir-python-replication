import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        assert sorted(get_all_brands(products)) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

    def test_only_invalid_or_missing_brands(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []

    def test_mixed_with_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_empty_input_list(self):
        assert get_all_brands([]) == []

    def test_case_insensitive_deduplication(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_whitespace_normalization(self):
        products = [
            {'brand': '  brand  '},
            {'brand': 'brand'},
        ]
        assert get_all_brands(products) == ['Brand']

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product1'},
            {'name': 'Product2'},
        ]
        assert get_all_brands(products) == []

    def test_mixed_valid_and_invalid(self):
        products = [
            {'brand': 'Valid1'},
            {'brand': None},
            {'brand': 'Valid2'},
            {'brand': ''},
            {'brand': 'Valid3'},
        ]
        assert sorted(get_all_brands(products)) == sorted(['Valid1', 'Valid2', 'Valid3'])

    def test_single_valid_brand(self):
        products = [
            {'brand': 'SingleBrand'},
        ]
        assert get_all_brands(products) == ['Singlebrand']

    def test_all_empty_strings(self):
        products = [
            {'brand': ''},
            {'brand': ''},
        ]
        assert get_all_brands(products) == []
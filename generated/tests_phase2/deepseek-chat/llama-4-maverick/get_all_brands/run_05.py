import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == ['Brandname1', 'Brandname2', 'Brandname3']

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
        products = []
        result = get_all_brands(products)
        assert result == []

    def test_case_insensitive_deduplication(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_whitespace_normalization(self):
        products = [
            {'brand': '  Brandname  '},
            {'brand': 'Brandname'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_title_case_normalization(self):
        products = [
            {'brand': 'brand name'},
            {'brand': 'Brand Name'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand Name']

    def test_missing_brand_key(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'Brand1'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand1']
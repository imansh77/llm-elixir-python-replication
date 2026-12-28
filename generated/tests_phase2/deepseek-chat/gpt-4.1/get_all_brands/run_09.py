import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    def test_normal_case_with_valid_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        assert get_all_brands(products) == ['Brandname1', 'Brandname2', 'Brandname3']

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
            {'brand': 'Brandname'},
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_whitespace_handling(self):
        products = [
            {'brand': '  Brandname  '},
            {'brand': 'Brandname'},
        ]
        assert get_all_brands(products) == ['Brandname']

    def test_normalization_to_capitalized(self):
        products = [
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
        ]
        assert get_all_brands(products) == ['Brandname']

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
            {'brand': ''},
            {'brand': 'Valid2'},
            {'brand': 'valid2'},
        ]
        assert get_all_brands(products) == ['Valid1', 'Valid2']
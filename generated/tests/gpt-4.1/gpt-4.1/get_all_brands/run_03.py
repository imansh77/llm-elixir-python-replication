# test_get_all_brands.py

import pytest
from implementation import get_all_brands

@pytest.fixture
def products_with_various_brands():
    return [
        {'brand': 'BrandA'},
        {'brand': 'BrandB'},
        {'brand': 'BrandC'},
        {'brand': 'BrandA'},  # duplicate
        {'brand': 'branda'},  # duplicate, different case
        {'brand': '  brandb  '},  # duplicate, whitespace
        {'brand': None},
        {'brand': ''},
        {'brand': ' '},
        {'brand': 'BRANDC'},  # duplicate, uppercase
    ]

@pytest.fixture
def products_with_only_invalid_brands():
    return [
        {'brand': None},
        {'brand': ''},
        {'brand': '   '},
        {'brand': None},
    ]

@pytest.fixture
def products_with_missing_brand_key():
    return [
        {},
        {'name': 'Product1'},
        {'brand': None},
        {'brand': ''},
    ]

@pytest.fixture
def products_with_mixed_cases_and_spaces():
    return [
        {'brand': 'BrandX'},
        {'brand': 'brandx'},
        {'brand': ' BRANDX '},
        {'brand': 'Brandx'},
        {'brand': 'bRaNdX'},
    ]

@pytest.fixture
def products_with_non_string_brands():
    return [
        {'brand': 123},
        {'brand': ['BrandY']},
        {'brand': {'name': 'BrandZ'}},
        {'brand': None},
        {'brand': ''},
    ]

class TestGetAllBrands:
    def test_normal_case_unique_brands(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_only_invalid_or_missing_brands(self, products_with_only_invalid_brands):
        result = get_all_brands(products_with_only_invalid_brands)
        assert result == []

    def test_empty_input_list(self):
        result = get_all_brands([])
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

    def test_case_insensitivity_and_whitespace(self, products_with_various_brands):
        result = get_all_brands(products_with_various_brands)
        # Only unique, normalized brands should remain
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_missing_brand_key(self, products_with_missing_brand_key):
        result = get_all_brands(products_with_missing_brand_key)
        assert result == []

    def test_mixed_cases_and_spaces(self, products_with_mixed_cases_and_spaces):
        result = get_all_brands(products_with_mixed_cases_and_spaces)
        assert result == ['Brandx']

    def test_non_string_brands_are_ignored(self, products_with_non_string_brands):
        result = get_all_brands(products_with_non_string_brands)
        assert result == []

    def test_brands_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  BrandA'},
            {'brand': 'BrandA  '},
            {'brand': '  branda  '},
        ]
        result = get_all_brands(products)
        assert result == ['Branda']

    def test_brands_with_mixed_valid_and_invalid(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'BrandB'},
            {'brand': 'brandb'},
            {'brand': ' '},
        ]
        result = get_all_brands(products)
        assert result == ['Branda', 'Brandb']

    def test_output_order_is_first_occurrence(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'branda'},
            {'brand': 'BrandC'},
            {'brand': 'brandb'},
        ]
        result = get_all_brands(products)
        # 'BrandA' and 'BrandB' should appear in the order of their first occurrence
        assert result == ['Branda', 'Brandb', 'Brandc']

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'Brand Name'},
            {'brand': 'brand name'},
            {'brand': ' BRAND NAME '},
        ]
        result = get_all_brands(products)
        assert result == ['Brand name']

    def test_brand_with_all_uppercase(self):
        products = [
            {'brand': 'BRANDX'},
            {'brand': 'brandx'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_brand_with_all_lowercase(self):
        products = [
            {'brand': 'brandx'},
            {'brand': 'BRANDX'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_brand_with_mixed_case_and_extra_spaces(self):
        products = [
            {'brand': '  bRaNdX  '},
            {'brand': 'BRANDX'},
            {'brand': 'brandx'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']
# test_get_all_brands.py

import pytest
from implementation import get_all_brands

class TestGetAllBrands:
    @pytest.fixture
    def products_with_valid_brands(self):
        return [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]

    @pytest.fixture
    def products_with_invalid_brands(self):
        return [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {},
        ]

    @pytest.fixture
    def products_with_duplicates_and_blanks(self):
        return [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]

    @pytest.fixture
    def products_with_mixed_cases(self):
        return [
            {'brand': 'apple'},
            {'brand': 'Apple'},
            {'brand': 'APPLE'},
            {'brand': 'aPpLe'},
        ]

    @pytest.fixture
    def products_with_leading_trailing_spaces(self):
        return [
            {'brand': '  Samsung'},
            {'brand': 'samsung  '},
            {'brand': '  SAMSUNG  '},
        ]

    @pytest.fixture
    def products_with_missing_brand_key(self):
        return [
            {'name': 'Product1'},
            {'brand': 'Sony'},
            {},
            {'brand': None},
        ]

    def test_returns_unique_brands_normal_case(self, products_with_valid_brands):
        result = get_all_brands(products_with_valid_brands)
        assert set(result) == {'Brandname1', 'Brandname2', 'Brandname3'}

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        result = get_all_brands(products_with_invalid_brands)
        assert result == []

    def test_deduplicates_and_normalizes_case(self, products_with_duplicates_and_blanks):
        result = get_all_brands(products_with_duplicates_and_blanks)
        assert result == ['Brandname'] or set(result) == {'Brandname'}

    def test_case_insensitivity_and_normalization(self, products_with_mixed_cases):
        result = get_all_brands(products_with_mixed_cases)
        assert result == ['Apple'] or set(result) == {'Apple'}

    def test_trims_whitespace_and_normalizes(self, products_with_leading_trailing_spaces):
        result = get_all_brands(products_with_leading_trailing_spaces)
        assert result == ['Samsung'] or set(result) == {'Samsung'}

    def test_handles_missing_brand_key(self, products_with_missing_brand_key):
        result = get_all_brands(products_with_missing_brand_key)
        assert result == ['Sony'] or set(result) == {'Sony'}

    def test_empty_input_returns_empty_list(self):
        result = get_all_brands([])
        assert result == []

    def test_all_none_and_empty_strings_returns_empty_list(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_multiple_brands_with_various_cases_and_spaces(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE '},
            {'brand': 'Adidas'},
            {'brand': 'adidas'},
            {'brand': '  PUMA'},
            {'brand': 'puma  '},
            {'brand': 'Reebok'},
            {'brand': 'reebok'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Nike', 'Adidas', 'Puma', 'Reebok'}

    def test_brand_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'The North Face'},
            {'brand': 'the north face'},
            {'brand': ' THE NORTH FACE '},
        ]
        result = get_all_brands(products)
        assert result == ['The North Face'] or set(result) == {'The North Face'}

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'Brand123'},
            {'brand': 'brand123'},
            {'brand': 'Brand!'},
            {'brand': 'brand!'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Brand123', 'Brand!'}

    def test_brand_key_exists_but_value_is_not_string(self):
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'ValidBrand'},
        ]
        # Only 'ValidBrand' should be included, non-string ignored by .strip().title()
        result = get_all_brands(products)
        assert result == ['Validbrand'] or set(result) == {'Validbrand'}
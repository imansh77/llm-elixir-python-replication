# test_get_all_brands.py

import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    def test_empty_input_returns_empty_list(self):
        # AAA: Arrange
        products = []
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []

    def test_all_none_and_empty_brands_returns_empty_list(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': None},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_single_valid_brand(self):
        products = [{'brand': 'Acme'}]
        result = get_all_brands(products)
        assert result == ['Acme']

    def test_multiple_unique_brands(self):
        products = [
            {'brand': 'Acme'},
            {'brand': 'Globex'},
            {'brand': 'Umbrella'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme', 'Globex', 'Umbrella']

    def test_duplicate_brands_case_insensitive(self):
        products = [
            {'brand': 'Acme'},
            {'brand': 'acme'},
            {'brand': 'ACME'},
            {'brand': 'AcMe'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']

    def test_duplicate_brands_with_whitespace(self):
        products = [
            {'brand': 'Acme'},
            {'brand': ' acme '},
            {'brand': '  ACME'},
            {'brand': 'Acme  '},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']

    def test_mixed_valid_and_invalid_brands(self):
        products = [
            {'brand': 'Acme'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'Globex'},
            {'brand': 'acme'},
            {'brand': '  '},
            {'brand': 'GLOBEX'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme', 'Globex']

    def test_brand_key_missing(self):
        products = [
            {'name': 'Widget'},
            {'brand': 'Acme'},
            {},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']

    def test_brand_value_is_not_string(self):
        products = [
            {'brand': 123},
            {'brand': ['Acme']},
            {'brand': {'name': 'Acme'}},
            {'brand': 'Acme'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']

    def test_brands_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  acme  '},
            {'brand': '  globex'},
            {'brand': 'umbrella  '},
        ]
        result = get_all_brands(products)
        assert result == ['Acme', 'Globex', 'Umbrella']

    def test_brands_with_internal_spaces_preserved(self):
        products = [
            {'brand': 'acme corp'},
            {'brand': 'ACME CORP'},
            {'brand': '  acme corp  '},
        ]
        result = get_all_brands(products)
        assert result == ['Acme corp']

    def test_order_of_first_appearance_preserved(self):
        products = [
            {'brand': 'acme'},
            {'brand': 'globex'},
            {'brand': 'umbrella'},
            {'brand': 'Acme'},
            {'brand': 'GLOBEX'},
            {'brand': 'Wayne'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme', 'Globex', 'Umbrella', 'Wayne']

    def test_all_invalid_types_and_missing_keys(self):
        products = [
            {},
            {'brand': None},
            {'brand': ''},
            {'brand': 0},
            {'brand': []},
            {'brand': {}},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_mixed_case_and_spaces(self):
        products = [
            {'brand': '  bRaNdNaMe  '},
            {'brand': 'brandname'},
            {'brand': 'BRANDNAME'},
            {'brand': 'BrandName'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_multiple_brands_some_duplicates(self):
        products = [
            {'brand': 'Acme'},
            {'brand': 'Globex'},
            {'brand': 'acme'},
            {'brand': 'Wayne'},
            {'brand': 'globex'},
            {'brand': 'LexCorp'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme', 'Globex', 'Wayne', 'Lexcorp']

    def test_brand_with_only_spaces(self):
        products = [
            {'brand': '   '},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_special_characters(self):
        products = [
            {'brand': 'acme!'},
            {'brand': 'ACME!'},
            {'brand': 'acme! '},
            {'brand': 'globex#'},
            {'brand': 'Globex#'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme!', 'Globex#']

    def test_brand_with_numbers(self):
        products = [
            {'brand': 'brand123'},
            {'brand': 'Brand123'},
            {'brand': 'BRAND123'},
            {'brand': 'brand124'},
        ]
        result = get_all_brands(products)
        assert result == ['Brand123', 'Brand124']
# test_get_all_brands.py

import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    def test_empty_input_returns_empty_list(self):
        # Arrange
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
            {'brand': ''},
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
            {'brand': 'acme'},
            {'brand': 'ACME'},
            {'brand': 'AcMe'},
            {'brand': 'Acme'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']

    def test_duplicate_brands_with_whitespace(self):
        products = [
            {'brand': ' acme '},
            {'brand': 'ACME'},
            {'brand': 'AcMe  '},
            {'brand': '  Acme'},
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
            {'brand': 'Acme'},
            {},
            {'brand': 'Globex'},
            {'foo': 'bar'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme', 'Globex']

    def test_brand_value_not_string(self):
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ['Acme']},
            {'brand': 'Acme'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']

    def test_brands_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  acme'},
            {'brand': 'globex  '},
            {'brand': '  umbrella  '},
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

    def test_order_of_first_occurrence_preserved(self):
        products = [
            {'brand': 'globex'},
            {'brand': 'acme'},
            {'brand': 'Globex'},
            {'brand': 'umbrella'},
            {'brand': 'ACME'},
        ]
        result = get_all_brands(products)
        assert result == ['Globex', 'Acme', 'Umbrella']

    def test_all_invalid_types(self):
        products = [
            {'brand': None},
            {'brand': 123},
            {'brand': []},
            {'brand': {}},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_only_spaces(self):
        products = [
            {'brand': '   '},
            {'brand': '\t'},
            {'brand': '\n'},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_case_and_spacing(self):
        products = [
            {'brand': '  acme  '},
            {'brand': 'ACME'},
            {'brand': 'AcMe'},
            {'brand': '  globex'},
            {'brand': 'GLOBEX  '},
            {'brand': 'Umbrella'},
            {'brand': 'umbrella'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme', 'Globex', 'Umbrella']

    def test_brand_with_special_characters(self):
        products = [
            {'brand': 'acme!'},
            {'brand': 'ACME!'},
            {'brand': 'Acme!'},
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
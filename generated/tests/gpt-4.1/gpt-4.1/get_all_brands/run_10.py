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
            {'brand': 'ACME'},
            {'brand': 'AcMe '},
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

    def test_brands_with_leading_and_trailing_whitespace(self):
        products = [
            {'brand': '  acme'},
            {'brand': 'acme  '},
            {'brand': '  ACME  '},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']

    def test_brands_with_internal_whitespace_preserved(self):
        products = [
            {'brand': 'acme corp'},
            {'brand': '  acme corp  '},
            {'brand': 'ACME CORP'},
        ]
        result = get_all_brands(products)
        assert result == ['Acme corp']

    def test_multiple_brands_with_varied_cases_and_spaces(self):
        products = [
            {'brand': 'acme'},
            {'brand': 'globex'},
            {'brand': 'Acme '},
            {'brand': 'GLOBEX'},
            {'brand': 'Initech'},
            {'brand': 'initech'},
            {'brand': '  initech  '},
        ]
        result = get_all_brands(products)
        assert result == ['Acme', 'Globex', 'Initech']

    def test_order_preserved_first_occurrence(self):
        products = [
            {'brand': 'globex'},
            {'brand': 'Acme'},
            {'brand': 'GLOBEX'},
            {'brand': 'acme'},
            {'brand': 'Umbrella'},
        ]
        result = get_all_brands(products)
        assert result == ['Globex', 'Acme', 'Umbrella']

    def test_brand_with_only_spaces_is_ignored(self):
        products = [
            {'brand': '   '},
            {'brand': 'Acme'},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == ['Acme']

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

    def test_example_from_specification_normal_case(self):
        products = [
            {'brand': 'Brandname1'},
            {'brand': 'Brandname2'},
            {'brand': 'Brandname3'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname1', 'Brandname2', 'Brandname3']

    def test_example_from_specification_only_invalid(self):
        products = [
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_example_from_specification_mixed_duplicates_and_blanks(self):
        products = [
            {'brand': 'Brandname'},
            {'brand': 'BrAnDNAme '},
            {'brand': 'Brandname'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']
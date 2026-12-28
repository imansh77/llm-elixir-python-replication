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
        # Act
        result = get_all_brands(products_with_valid_brands)
        # Assert
        assert set(result) == {'Brandname1', 'Brandname2', 'Brandname3'}
        assert len(result) == 3

    def test_returns_empty_list_for_only_invalid_brands(self, products_with_invalid_brands):
        result = get_all_brands(products_with_invalid_brands)
        assert result == []

    def test_deduplicates_and_normalizes_case(self, products_with_duplicates_and_blanks):
        result = get_all_brands(products_with_duplicates_and_blanks)
        assert result == ['Brandname'] or set(result) == {'Brandname'}
        assert len(result) == 1

    def test_empty_input_returns_empty_list(self):
        result = get_all_brands([])
        assert result == []

    def test_case_insensitivity_and_normalization(self, products_with_mixed_cases):
        result = get_all_brands(products_with_mixed_cases)
        assert result == ['Apple'] or set(result) == {'Apple'}
        assert len(result) == 1

    def test_leading_trailing_spaces_are_stripped(self, products_with_leading_trailing_spaces):
        result = get_all_brands(products_with_leading_trailing_spaces)
        assert result == ['Samsung'] or set(result) == {'Samsung'}
        assert len(result) == 1

    def test_missing_brand_key_is_ignored(self, products_with_missing_brand_key):
        result = get_all_brands(products_with_missing_brand_key)
        assert result == ['Sony'] or set(result) == {'Sony'}
        assert len(result) == 1

    def test_multiple_brands_with_various_cases_and_spaces(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE '},
            {'brand': 'Adidas'},
            {'brand': 'adidas'},
            {'brand': 'Puma'},
            {'brand': '  puma  '},
            {'brand': ''},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Nike', 'Adidas', 'Puma'}
        assert len(result) == 3

    def test_all_brands_none_or_empty(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_with_numbers_and_symbols(self):
        products = [
            {'brand': 'brand123'},
            {'brand': 'Brand123'},
            {'brand': 'brand!@#'},
            {'brand': 'BRAND!@#'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Brand123', 'Brand!@#'}
        assert len(result) == 2

    def test_brand_key_exists_but_value_is_not_string(self):
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'ValidBrand'},
        ]
        # The implementation assumes brand is string or None, so 123 will be converted to '123'
        result = get_all_brands(products)
        assert set(result) == {'Validbrand', '123'}
        assert len(result) == 2

    def test_order_of_output_is_not_guaranteed(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'apple'},
            {'brand': 'Banana'},
        ]
        result = get_all_brands(products)
        # Output order is not guaranteed due to set usage
        assert set(result) == {'Zebra', 'Apple', 'Banana'}
        assert len(result) == 3
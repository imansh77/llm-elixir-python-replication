import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Test suite for get_all_brands function."""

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

    def test_empty_product_list(self):
        result = get_all_brands([])
        assert result == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_case_insensitive_deduplication(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'NiKe'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_whitespace_stripped_from_brands(self):
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_brand_key_missing_entirely(self):
        products = [
            {'name': 'Product A'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_brand_value_non_string_type(self):
        products = [
            {'brand': 123},
            {'brand': ['list']},
            {'brand': {'nested': 'dict'}},
            {'brand': True},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_whitespace_only_brand_is_filtered(self):
        products = [
            {'brand': '   '},
            {'brand': '\t\n'},
            {'brand': 'RealBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Realbrand']

    def test_preserves_order_of_first_occurrence(self):
        products = [
            {'brand': 'Zeta'},
            {'brand': 'Alpha'},
            {'brand': 'zeta'},
            {'brand': 'Beta'},
        ]
        result = get_all_brands(products)
        assert result == ['Zeta', 'Alpha', 'Beta']

    def test_capitalization_normalization(self):
        products = [
            {'brand': 'bRaNdNaMe'},
        ]
        result = get_all_brands(products)
        assert result == ['Brandname']

    def test_uppercase_brand_normalized(self):
        products = [
            {'brand': 'ADIDAS'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_lowercase_brand_normalized(self):
        products = [
            {'brand': 'adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_mixed_case_with_internal_capitals(self):
        products = [
            {'brand': 'McDonald'},
        ]
        result = get_all_brands(products)
        assert result == ['Mcdonald']

    def test_single_product_single_brand(self):
        products = [{'brand': 'SoloBrand'}]
        result = get_all_brands(products)
        assert result == ['Solobrand']

    def test_multiple_products_same_brand_different_cases_and_spaces(self):
        products = [
            {'brand': 'Sony'},
            {'brand': ' sony '},
            {'brand': 'SONY'},
            {'brand': 'SoNy'},
        ]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand99'

    def test_numeric_string_brand(self):
        products = [{'brand': '123'}]
        result = get_all_brands(products)
        assert result == ['123']

    def test_brand_with_special_characters(self):
        products = [{'brand': "O'Brien & Co."}]
        result = get_all_brands(products)
        assert result == ["O'brien & co."]

    def test_return_type_is_list(self):
        products = [{'brand': 'TestBrand'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_return_type_is_empty_list_not_none(self):
        result = get_all_brands([])
        assert result == []
        assert isinstance(result, list)

    def test_products_with_extra_keys_ignored(self):
        products = [
            {'brand': 'TestBrand', 'price': 10, 'name': 'Product'},
        ]
        result = get_all_brands(products)
        assert result == ['Testbrand']

    def test_duplicate_brands_with_mixed_whitespace_and_case(self):
        products = [
            {'brand': 'Coca-Cola'},
            {'brand': 'coca-cola'},
            {'brand': ' COCA-COLA '},
        ]
        result = get_all_brands(products)
        assert result == ['Coca-cola']

    def test_single_character_brand(self):
        products = [{'brand': 'X'}]
        result = get_all_brands(products)
        assert result == ['X']

    def test_brand_key_with_none_and_valid_mixed(self):
        products = [
            {'brand': None},
            {'brand': 'ValidOne'},
            {'brand': None},
            {'brand': 'ValidTwo'},
        ]
        result = get_all_brands(products)
        assert result == ['Validone', 'Validtwo']
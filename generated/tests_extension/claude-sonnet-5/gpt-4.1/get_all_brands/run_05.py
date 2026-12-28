import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    """Test suite for the get_all_brands function."""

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

    def test_empty_input_list(self):
        result = get_all_brands([])
        assert result == []

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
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

    def test_whitespace_stripped(self):
        products = [
            {'brand': '  Adidas  '},
            {'brand': 'Adidas'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas']

    def test_whitespace_only_brand_is_filtered(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product without brand key'}]
        result = get_all_brands(products)
        assert result == []

    def test_mixed_missing_and_valid_brands(self):
        products = [
            {'name': 'No brand here'},
            {'brand': 'Puma'},
            {'brand': None},
        ]
        result = get_all_brands(products)
        assert result == ['Puma']

    def test_brand_capitalization_normalization(self):
        products = [
            {'brand': 'adidas'},
            {'brand': 'PUMA'},
            {'brand': 'nIkE'},
        ]
        result = get_all_brands(products)
        assert result == ['Adidas', 'Puma', 'Nike']

    def test_non_string_brand_values_ignored(self):
        products = [
            {'brand': 123},
            {'brand': 45.6},
            {'brand': True},
            {'brand': []},
            {'brand': {}},
            {'brand': 'ValidBrand'},
        ]
        result = get_all_brands(products)
        assert result == ['Validbrand']

    def test_preserves_first_occurrence_order(self):
        products = [
            {'brand': 'Zebra'},
            {'brand': 'Apple'},
            {'brand': 'Mango'},
            {'brand': 'apple'},
        ]
        result = get_all_brands(products)
        assert result == ['Zebra', 'Apple', 'Mango']

    def test_single_product_with_valid_brand(self):
        products = [{'brand': 'SoloBrand'}]
        result = get_all_brands(products)
        assert result == ['Solobrand']

    def test_single_product_with_invalid_brand(self):
        products = [{'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_large_list_of_unique_brands(self):
        products = [{'brand': f'Brand{i}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 100
        assert result[0] == 'Brand0'
        assert result[-1] == 'Brand99'

    def test_large_list_with_many_duplicates(self):
        products = [{'brand': 'Duplicate'} for _ in range(50)]
        result = get_all_brands(products)
        assert result == ['Duplicate']

    def test_brand_with_mixed_case_and_whitespace_combo(self):
        products = [
            {'brand': '  BrandX  '},
            {'brand': 'brandx'},
            {'brand': 'BRANDX '},
        ]
        result = get_all_brands(products)
        assert result == ['Brandx']

    def test_result_is_list_type(self):
        products = [{'brand': 'TestBrand'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_result_elements_are_strings(self):
        products = [{'brand': 'TestBrand'}, {'brand': 'AnotherBrand'}]
        result = get_all_brands(products)
        assert all(isinstance(b, str) for b in result)

    def test_single_character_brand(self):
        products = [{'brand': 'a'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_brand_with_numbers_and_letters(self):
        products = [{'brand': 'brand123'}]
        result = get_all_brands(products)
        assert result == ['Brand123']

    def test_multiple_products_no_brand_key_at_all(self):
        products = [{}, {}, {}]
        result = get_all_brands(products)
        assert result == []

    def test_does_not_mutate_input(self):
        products = [
            {'brand': 'OriginalBrand'},
            {'brand': None},
        ]
        original_copy = [dict(p) for p in products]
        get_all_brands(products)
        assert products == original_copy
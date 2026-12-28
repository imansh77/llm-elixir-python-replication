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
        assert sorted(result) == sorted(['Brandname1', 'Brandname2', 'Brandname3'])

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

    def test_case_insensitive_deduplication(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'APPLE'},
            {'brand': 'Apple'},
            {'brand': 'ApPlE'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple']

    def test_whitespace_stripped_from_brands(self):
        products = [
            {'brand': '  Nike  '},
            {'brand': 'Nike'},
            {'brand': ' nike'},
        ]
        result = get_all_brands(products)
        assert result == ['Nike']

    def test_single_valid_brand(self):
        products = [{'brand': 'Sony'}]
        result = get_all_brands(products)
        assert result == ['Sony']

    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}, {'brand': None}]
        result = get_all_brands(products)
        assert result == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        result = get_all_brands(products)
        assert result == []

    def test_whitespace_only_brand_treated_as_empty(self):
        products = [{'brand': '   '}]
        result = get_all_brands(products)
        assert result == []

    def test_missing_brand_key(self):
        products = [{'name': 'Product1'}, {'brand': 'Toyota'}]
        result = get_all_brands(products)
        assert result == ['Toyota']

    def test_multiple_unique_brands_no_duplicates(self):
        products = [
            {'brand': 'Adidas'},
            {'brand': 'Puma'},
            {'brand': 'Reebok'},
        ]
        result = get_all_brands(products)
        assert sorted(result) == sorted(['Adidas', 'Puma', 'Reebok'])

    def test_result_contains_only_strings(self):
        products = [{'brand': 'Samsung'}, {'brand': 'Lg'}]
        result = get_all_brands(products)
        assert all(isinstance(brand, str) for brand in result)

    def test_result_type_is_list(self):
        products = [{'brand': 'Dell'}]
        result = get_all_brands(products)
        assert isinstance(result, list)

    def test_normalization_to_title_case(self):
        products = [
            {'brand': 'MICROSOFT'},
            {'brand': 'microsoft'},
        ]
        result = get_all_brands(products)
        assert result == ['Microsoft']

    def test_brand_with_multiple_words(self):
        products = [{'brand': 'hewlett packard'}]
        result = get_all_brands(products)
        assert result == ['Hewlett Packard']

    def test_mixed_valid_and_missing_brand_keys(self):
        products = [
            {'brand': 'Canon'},
            {'other_key': 'value'},
            {'brand': None},
            {'brand': ''},
            {'brand': 'canon'},
        ]
        result = get_all_brands(products)
        assert result == ['Canon']

    def test_large_number_of_products(self):
        products = [{'brand': f'Brand{i % 10}'} for i in range(100)]
        result = get_all_brands(products)
        assert len(result) == 10
        assert all(f'Brand{i}' in result for i in range(10))

    def test_no_duplicates_in_result(self):
        products = [
            {'brand': 'X'},
            {'brand': 'x'},
            {'brand': 'X'},
            {'brand': 'X '},
        ]
        result = get_all_brands(products)
        assert len(result) == 1
        assert result == ['X']

    def test_brand_with_leading_trailing_and_internal_spaces(self):
        products = [{'brand': '  nike air  '}]
        result = get_all_brands(products)
        assert result == ['Nike Air']

    def test_single_character_brand(self):
        products = [{'brand': 'a'}]
        result = get_all_brands(products)
        assert result == ['A']

    def test_numeric_string_brand(self):
        products = [{'brand': '123'}]
        result = get_all_brands(products)
        assert result == ['123']

    def test_output_does_not_contain_none_or_empty(self):
        products = [
            {'brand': 'Valid'},
            {'brand': None},
            {'brand': ''},
        ]
        result = get_all_brands(products)
        assert None not in result
        assert '' not in result
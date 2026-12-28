# test_implementation.py
from implementation import get_all_brands

def test_get_all_brands_normal_case():
    products = [
        {'brand': 'Brandname1'},
        {'brand': 'Brandname2'},
        {'brand': 'Brandname3'},
    ]
    expected = ['Brandname1', 'Brandname2', 'Brandname3']
    assert get_all_brands(products) == expected

def test_get_all_brands_only_invalid_brands():
    products = [
        {'brand': None},
        {'brand': ''},
    ]
    expected = []
    assert get_all_brands(products) == expected

def test_get_all_brands_mixed_with_duplicates_and_blanks():
    products = [
        {'brand': 'Brandname'},
        {'brand': 'BrAnDNAme '},
        {'brand': 'Brandname'},
        {'brand': None},
        {'brand': ''},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_empty_input_list():
    products = []
    expected = []
    assert get_all_brands(products) == expected

def test_get_all_brands_case_insensitivity():
    products = [
        {'brand': 'brandname'},
        {'brand': 'BRANDNAME'},
        {'brand': 'BrAnDNAme'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_strip_whitespace():
    products = [
        {'brand': ' Brandname '},
        {'brand': 'Brandname'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

def test_get_all_brands_non_string_brand_values():
    products = [
        {'brand': 123},
        {'brand': True},
    ]
    # The function should ignore non-string brand values
    expected = []
    assert get_all_brands(products) == expected

def test_get_all_brands_missing_brand_key():
    products = [
        {'name': 'Product1'},
        {'brand': 'Brandname'},
    ]
    expected = ['Brandname']
    assert get_all_brands(products) == expected

class TestGetAllBrandsEdgeCases:
    def test_all_none_brands(self):
        products = [{'brand': None}, {'brand': None}]
        assert get_all_brands(products) == []

    def test_all_empty_string_brands(self):
        products = [{'brand': ''}, {'brand': ''}]
        assert get_all_brands(products) == []

    def test_mixture_of_valid_and_invalid_brands(self):
        products = [{'brand': 'Valid'}, {'brand': None}, {'brand': ''}]
        assert get_all_brands(products) == ['Valid']

def test_get_all_brands_large_input():
    num_products = 1000
    products = [{'brand': f'Brand{i}'} for i in range(num_products)]
    expected = [f'Brand{i}' for i in range(num_products)]
    assert sorted(get_all_brands(products)) == sorted(expected)
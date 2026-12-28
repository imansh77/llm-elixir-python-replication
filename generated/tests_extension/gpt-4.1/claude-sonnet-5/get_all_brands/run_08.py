# test_get_all_brands.py

import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    @pytest.mark.parametrize(
        "products,expected",
        [
            # Normal case with valid brands
            (
                [
                    {'brand': 'Brandname1'},
                    {'brand': 'Brandname2'},
                    {'brand': 'Brandname3'},
                ],
                ['Brandname1', 'Brandname2', 'Brandname3'],
            ),
            # Only invalid or missing brands
            (
                [
                    {'brand': None},
                    {'brand': ''},
                ],
                [],
            ),
            # Mixed with duplicates and blanks
            (
                [
                    {'brand': 'Brandname'},
                    {'brand': 'BrAnDNAme '},
                    {'brand': 'Brandname'},
                    {'brand': None},
                    {'brand': ''},
                ],
                ['Brandname'],
            ),
            # Empty input list
            (
                [],
                [],
            ),
            # Brands with leading/trailing whitespace
            (
                [
                    {'brand': '  brandA  '},
                    {'brand': 'BrandA'},
                    {'brand': '  BRANDA'},
                ],
                ['Branda'],
            ),
            # Brands with different cases and spaces
            (
                [
                    {'brand': 'apple'},
                    {'brand': 'Apple '},
                    {'brand': 'APPLE'},
                    {'brand': ' aPPle'},
                ],
                ['Apple'],
            ),
            # Brands with only whitespace
            (
                [
                    {'brand': '   '},
                    {'brand': '\t'},
                    {'brand': '\n'},
                ],
                [],
            ),
            # Brands with mixed valid and invalid entries
            (
                [
                    {'brand': 'Sony'},
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 'sony'},
                    {'brand': 'SONY '},
                    {'brand': 'Samsung'},
                    {'brand': 'samsung'},
                ],
                ['Sony', 'Samsung'],
            ),
            # Brands with missing 'brand' key
            (
                [
                    {'name': 'Product1'},
                    {'brand': 'BrandX'},
                    {},
                    {'brand': None},
                ],
                ['Brandx'],
            ),
            # Brands with non-string types
            (
                [
                    {'brand': 123},
                    {'brand': ['BrandY']},
                    {'brand': {'name': 'BrandZ'}},
                    {'brand': 'BrandY'},
                ],
                ['Brandy'],
            ),
            # Brands with multiple words and mixed case
            (
                [
                    {'brand': 'the north face'},
                    {'brand': 'The North Face'},
                    {'brand': 'THE NORTH FACE'},
                ],
                ['The north face'],
            ),
            # Brands with special characters
            (
                [
                    {'brand': 'L\'Oréal'},
                    {'brand': 'l\'oréal'},
                    {'brand': 'L\'oréal '},
                ],
                ["L'oréal"],
            ),
        ]
    )
    def test_get_all_brands_various_cases(self, products, expected):
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == expected

    def test_order_of_first_appearance_is_preserved(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'adidas'},
            {'brand': 'Nike'},
            {'brand': 'Puma'},
            {'brand': 'ADIDAS'},
            {'brand': 'puma'},
        ]
        expected = ['Nike', 'Adidas', 'Puma']
        result = get_all_brands(products)
        assert result == expected

    def test_all_invalid_brands_returns_empty_list(self):
        products = [
            {'brand': None},
            {'brand': ''},
            {'brand': '   '},
            {'brand': 0},
            {'brand': []},
            {'brand': {}},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_brand_key_missing_in_all_products(self):
        products = [
            {'name': 'Product1'},
            {'id': 2},
            {},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_single_valid_brand(self):
        products = [
            {'brand': 'uniqlo'},
        ]
        result = get_all_brands(products)
        assert result == ['Uniqlo']

    def test_multiple_products_same_brand_different_cases(self):
        products = [
            {'brand': 'Reebok'},
            {'brand': 'reebok'},
            {'brand': 'REEBOK'},
            {'brand': 'ReeBok'},
        ]
        result = get_all_brands(products)
        assert result == ['Reebok']

    def test_brand_with_internal_spaces(self):
        products = [
            {'brand': 'new balance'},
            {'brand': 'New Balance'},
            {'brand': 'NEW BALANCE'},
        ]
        result = get_all_brands(products)
        assert result == ['New balance']

    def test_brand_with_leading_trailing_spaces_and_case(self):
        products = [
            {'brand': '   asics'},
            {'brand': 'ASICS   '},
            {'brand': 'Asics'},
        ]
        result = get_all_brands(products)
        assert result == ['Asics']
# test_get_all_brands.py

import pytest
from implementation import get_all_brands


class TestGetAllBrands:
    @pytest.mark.parametrize(
        "products,expected",
        [
            # Normal case: distinct brands, already normalized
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
                    {'brand': 'BrandB'},
                    {'brand': '  '},
                    {'brand': '\tBrandA\n'},
                ],
                ['Branda', 'Brandb'],
            ),
            # Brands with only whitespace
            (
                [
                    {'brand': '   '},
                    {'brand': '\n\t'},
                ],
                [],
            ),
            # Brands with different cases and spaces
            (
                [
                    {'brand': 'sony'},
                    {'brand': 'SONY'},
                    {'brand': 'Sony '},
                    {'brand': 'SoNy'},
                ],
                ['Sony'],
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
            # Brands with numbers and special characters
            (
                [
                    {'brand': 'brand123'},
                    {'brand': 'Brand123'},
                    {'brand': 'BRAND123'},
                    {'brand': 'brand!'},
                    {'brand': 'Brand!'},
                ],
                ['Brand123', 'Brand!'],
            ),
            # Brands with mixed valid and invalid types
            (
                [
                    {'brand': 123},
                    {'brand': None},
                    {'brand': 'Brand'},
                    {'brand': ''},
                    {'brand': ['Brand']},
                ],
                ['Brand'],
            ),
            # Brands with all invalid types
            (
                [
                    {'brand': 123},
                    {'brand': None},
                    {'brand': []},
                    {'brand': {}},
                ],
                [],
            ),
            # Brands with multiple duplicates, different cases, and order
            (
                [
                    {'brand': 'apple'},
                    {'brand': 'Apple'},
                    {'brand': 'APPLE'},
                    {'brand': 'samsung'},
                    {'brand': 'Samsung'},
                    {'brand': 'SAMSUNG'},
                    {'brand': 'Apple'},
                    {'brand': 'samsung'},
                ],
                ['Apple', 'Samsung'],
            ),
            # Brands with single valid brand, repeated
            (
                [
                    {'brand': 'nike'},
                    {'brand': 'NIKE'},
                    {'brand': 'Nike'},
                ],
                ['Nike'],
            ),
            # Brands with special unicode characters
            (
                [
                    {'brand': 'café'},
                    {'brand': 'CAFÉ'},
                    {'brand': 'Café'},
                ],
                ['Café'],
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
            {'brand': 'delta'},
            {'brand': 'alpha'},
            {'brand': 'bravo'},
            {'brand': 'Alpha'},
            {'brand': 'BRAVO'},
            {'brand': 'delta'},
        ]
        expected = ['Delta', 'Alpha', 'Bravo']
        result = get_all_brands(products)
        assert result == expected

    def test_brand_key_missing_in_all_products(self):
        products = [
            {'name': 'Product1'},
            {'id': 2},
            {},
        ]
        assert get_all_brands(products) == []

    def test_brand_is_empty_string_and_none(self):
        products = [
            {'brand': ''},
            {'brand': None},
        ]
        assert get_all_brands(products) == []

    def test_brand_is_whitespace_only(self):
        products = [
            {'brand': '   '},
            {'brand': '\n'},
        ]
        assert get_all_brands(products) == []

    def test_brand_with_leading_and_trailing_spaces(self):
        products = [
            {'brand': '  testbrand  '},
            {'brand': 'TestBrand'},
        ]
        assert get_all_brands(products) == ['Testbrand']

    def test_brand_with_mixed_types(self):
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': 'Brand'},
            {'brand': ''},
            {'brand': ['Brand']},
        ]
        assert get_all_brands(products) == ['Brand']
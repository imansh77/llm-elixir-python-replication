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
            # All brands are None
            (
                [
                    {'brand': None},
                    {'brand': None},
                ],
                [],
            ),
            # All brands are empty strings
            (
                [
                    {'brand': ''},
                    {'brand': '   '},
                ],
                [],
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
                    {'brand': '  brandA'},
                ],
                ['Branda', 'Brandb'],
            ),
            # Brands with different cases and whitespace
            (
                [
                    {'brand': 'sony'},
                    {'brand': 'SONY '},
                    {'brand': ' SoNy'},
                    {'brand': 'Samsung'},
                    {'brand': 'SAMSUNG'},
                ],
                ['Sony', 'Samsung'],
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
                    {'brand': 'Apple'},
                    {'brand': None},
                    {'brand': 'apple '},
                    {'brand': ''},
                    {'brand': 'APPLE'},
                    {'brand': 'Samsung'},
                    {'brand': 'samsung'},
                ],
                ['Apple', 'Samsung'],
            ),
            # Brands with numbers and special characters
            (
                [
                    {'brand': 'brand123'},
                    {'brand': 'Brand123'},
                    {'brand': 'brand!'},
                    {'brand': 'BRAND!'},
                ],
                ['Brand123', 'Brand!'],
            ),
            # Brands with only one valid brand
            (
                [
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 'UniqueBrand'},
                ],
                ['Uniquebrand'],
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
            # Brands with non-string types (should be ignored)
            (
                [
                    {'brand': 123},
                    {'brand': ['Brand']},
                    {'brand': {'name': 'Brand'}},
                    {'brand': 'ValidBrand'},
                ],
                ['Validbrand'],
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
            {'brand': 'sony'},
            {'brand': 'Samsung'},
            {'brand': 'SONY'},
            {'brand': 'apple'},
            {'brand': 'SAMSUNG'},
            {'brand': 'Apple'},
        ]
        expected = ['Sony', 'Samsung', 'Apple']
        result = get_all_brands(products)
        assert result == expected

    def test_no_side_effects_on_input(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandA'},
        ]
        products_copy = [dict(p) for p in products]
        _ = get_all_brands(products)
        assert products == products_copy

    @pytest.mark.parametrize(
        "products",
        [
            [{'brand': None}],
            [{'brand': ''}],
            [{'brand': '   '}],
            [{'brand': None}, {'brand': ''}, {'brand': '   '}],
            [],
        ]
    )
    def test_returns_empty_list_when_no_valid_brands(self, products):
        result = get_all_brands(products)
        assert result == []

    def test_brand_key_missing_in_some_products(self):
        products = [
            {'name': 'Product1'},
            {'brand': 'BrandA'},
            {'brand': None},
            {},
            {'brand': 'BrandB'},
        ]
        expected = ['Branda', 'Brandb']
        result = get_all_brands(products)
        assert result == expected
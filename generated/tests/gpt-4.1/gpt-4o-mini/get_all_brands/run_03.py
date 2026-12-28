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
                    {'brand': 'BrandA'},
                    {'brand': 'branda'},
                ],
                ['Branda'],
            ),
            # Brands with different cases and whitespace
            (
                [
                    {'brand': 'sony'},
                    {'brand': 'SONY '},
                    {'brand': ' SoNy'},
                    {'brand': 'sony'},
                ],
                ['Sony'],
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
            # Brands with only whitespace and valid brands
            (
                [
                    {'brand': '   '},
                    {'brand': 'BrandX'},
                    {'brand': '   '},
                ],
                ['Brandx'],
            ),
            # Brands with missing 'brand' key
            (
                [
                    {'brand': 'BrandA'},
                    {},
                    {'brand': 'BrandB'},
                ],
                ['Branda', 'Brandb'],
            ),
            # Brands with mixed valid and invalid types
            (
                [
                    {'brand': 'BrandA'},
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 123},
                    {'brand': ['BrandA']},
                ],
                ['Branda'],
            ),
        ]
    )
    def test_get_all_brands_various_cases(self, products, expected):
        # Act
        result = get_all_brands(products)
        # Assert
        # Since the output order is not guaranteed, compare as sets
        assert set(result) == set(expected)
        # Ensure all items are strings and capitalized
        for brand in result:
            assert isinstance(brand, str)
            assert brand == brand.capitalize()

    def test_get_all_brands_preserves_uniqueness_case_insensitive(self):
        products = [
            {'brand': 'apple'},
            {'brand': 'Apple'},
            {'brand': 'APPLE'},
            {'brand': 'aPpLe'},
        ]
        result = get_all_brands(products)
        assert result == ['Apple'] or set(result) == {'Apple'}

    def test_get_all_brands_ignores_non_string_brand(self):
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': ['BrandA']},
            {'brand': {'name': 'BrandA'}},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_get_all_brands_multiple_unique_brands(self):
        products = [
            {'brand': 'nike'},
            {'brand': 'adidas'},
            {'brand': 'puma'},
            {'brand': 'Nike'},
            {'brand': 'ADIDAS'},
            {'brand': 'Puma'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Nike', 'Adidas', 'Puma'}

    def test_get_all_brands_brand_key_missing(self):
        products = [
            {},
            {'brand': 'BrandA'},
            {},
            {'brand': 'BrandB'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Branda', 'Brandb'}
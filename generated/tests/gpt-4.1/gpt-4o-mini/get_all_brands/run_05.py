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
                    {'brand': '  brandb'},
                ],
                ['Branda', 'Brandb'],
            ),
            # Brands with different cases and whitespace
            (
                [
                    {'brand': 'apple'},
                    {'brand': 'Apple '},
                    {'brand': 'APPLE'},
                    {'brand': ' aPPle'},
                ],
                ['Apple'],
            ),
            # Brands with mixed valid and invalid entries
            (
                [
                    {'brand': 'Sony'},
                    {'brand': None},
                    {'brand': 'sony'},
                    {'brand': ''},
                    {'brand': 'SONY'},
                    {'brand': 'Samsung'},
                ],
                ['Sony', 'Samsung'],
            ),
            # Brands with numbers and special characters
            (
                [
                    {'brand': 'brand123'},
                    {'brand': 'Brand123'},
                    {'brand': 'brand!@#'},
                    {'brand': 'BRAND!@#'},
                ],
                ['Brand123', 'Brand!@#'],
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
            # Brands with missing 'brand' key
            (
                [
                    {'name': 'Product1'},
                    {'brand': 'BrandX'},
                    {},
                ],
                ['Brandx'],
            ),
        ]
    )
    def test_get_all_brands_various_cases(self, products, expected):
        # Act
        result = get_all_brands(products)
        # Assert
        # Since the output order is not guaranteed, compare as sets
        assert set(result) == set(expected)
        # Ensure all brands are capitalized
        for brand in result:
            assert brand == brand.capitalize()
            assert isinstance(brand, str)
            assert brand.strip() == brand

    def test_get_all_brands_does_not_modify_input(self):
        # Arrange
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandA'},
        ]
        products_copy = [dict(p) for p in products]
        # Act
        _ = get_all_brands(products)
        # Assert
        assert products == products_copy

    def test_get_all_brands_with_non_string_brand(self):
        # Arrange
        products = [
            {'brand': 123},
            {'brand': None},
            {'brand': ''},
            {'brand': 'ValidBrand'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == ['Validbrand']

    def test_get_all_brands_with_multiple_duplicates_and_cases(self):
        # Arrange
        products = [
            {'brand': 'nike'},
            {'brand': 'NIKE'},
            {'brand': 'Nike'},
            {'brand': 'nIkE'},
            {'brand': 'adidas'},
            {'brand': 'ADIDAS'},
            {'brand': 'Adidas'},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert set(result) == {'Nike', 'Adidas'}

    def test_get_all_brands_with_only_missing_brand_key(self):
        # Arrange
        products = [
            {'name': 'Product1'},
            {'id': 2},
            {},
        ]
        # Act
        result = get_all_brands(products)
        # Assert
        assert result == []
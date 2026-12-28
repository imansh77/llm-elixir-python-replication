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
                    {'brand': 'Branda'},
                    {'brand': 'BRANDA'},
                ],
                ['Branda'],
            ),
            # Brands with mixed case and whitespace
            (
                [
                    {'brand': 'brandX'},
                    {'brand': ' BRANDx '},
                    {'brand': 'Brandx'},
                ],
                ['Brandx'],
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
            # Brands with missing 'brand' key
            (
                [
                    {'name': 'Product1'},
                    {'brand': 'BrandA'},
                    {},
                ],
                ['Branda'],
            ),
            # Brands with mixed valid and invalid entries
            (
                [
                    {'brand': 'BrandA'},
                    {'brand': None},
                    {'brand': ''},
                    {'brand': 'BrandB'},
                    {'brand': 'brandb'},
                    {'brand': 'BRANDA'},
                ],
                ['Branda', 'Brandb'],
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

    def test_get_all_brands_no_brand_key(self):
        products = [{'name': 'Product1'}, {'name': 'Product2'}]
        result = get_all_brands(products)
        assert result == []

    def test_get_all_brands_brand_is_not_str_or_none(self):
        products = [
            {'brand': 123},
            {'brand': ['BrandA']},
            {'brand': {'name': 'BrandA'}},
            {'brand': True},
        ]
        result = get_all_brands(products)
        assert result == []

    def test_get_all_brands_preserves_uniqueness_case_insensitive(self):
        products = [
            {'brand': 'brandA'},
            {'brand': 'BRANDA'},
            {'brand': 'Branda'},
            {'brand': 'bRaNdA'},
        ]
        result = get_all_brands(products)
        assert result == ['Branda'] or result == ['Branda']

    def test_get_all_brands_multiple_unique_brands(self):
        products = [
            {'brand': 'BrandA'},
            {'brand': 'BrandB'},
            {'brand': 'BrandC'},
            {'brand': 'brandb'},
            {'brand': 'BRANDC'},
            {'brand': 'branda'},
        ]
        result = get_all_brands(products)
        assert set(result) == {'Branda', 'Brandb', 'Brandc'}

    def test_get_all_brands_empty_and_none_mixed(self):
        products = [
            {'brand': ''},
            {'brand': None},
            {'brand': ' '},
            {'brand': '\t'},
            {'brand': '\n'},
        ]
        result = get_all_brands(products)
        assert result == []
import pytest
from unittest.mock import MagicMock, patch
from praktikum.burger import Burger


class TestBurger:

    @pytest.fixture
    def burger(self):
        return Burger()

    @pytest.fixture
    def mock_bun(self):
        return MagicMock()

    @pytest.fixture
    def mock_ingredient(self):
        return MagicMock()

    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients == [mock_ingredient]

    def test_remove_ingredient(self, burger):
        mock_ingredient_1 = MagicMock()
        mock_ingredient_2 = MagicMock()
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)
        burger.remove_ingredient(0)
        assert burger.ingredients == [mock_ingredient_2]

    def test_move_ingredient(self, burger):
        mock_ingredient_1 = MagicMock()
        mock_ingredient_2 = MagicMock()
        mock_ingredient_3 = MagicMock()
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)
        burger.add_ingredient(mock_ingredient_3)
        burger.move_ingredient(0, 2)
        assert burger.ingredients == [mock_ingredient_2, mock_ingredient_3, mock_ingredient_1]

    @pytest.mark.parametrize('bun_price, ingredients_prices, expected_price', [
        (100, [50, 30], 280),
        (200, [100], 500),
        (0, [0, 0, 0], 0),
        (150, [], 300),
        (50.5, [10.5, 20.5], 132.0),
    ])
    def test_get_price(self, burger, mock_bun, bun_price, ingredients_prices, expected_price):
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)
        for price in ingredients_prices:
            mock_ingredient = MagicMock()
            mock_ingredient.get_price.return_value = price
            burger.add_ingredient(mock_ingredient)
        assert burger.get_price() == expected_price

    def test_get_receipt(self, burger, mock_bun):
        mock_bun.get_name.return_value = 'black bun'
        mock_bun.get_price.return_value = 100
        burger.set_buns(mock_bun)
        mock_sauce = MagicMock()
        mock_sauce.get_name.return_value = 'hot sauce'
        mock_sauce.get_type.return_value = 'SAUCE'
        mock_sauce.get_price.return_value = 50
        burger.add_ingredient(mock_sauce)
        mock_filling = MagicMock()
        mock_filling.get_name.return_value = 'cutlet'
        mock_filling.get_type.return_value = 'FILLING'
        mock_filling.get_price.return_value = 75
        burger.add_ingredient(mock_filling)
        expected_receipt = (
            '(==== black bun ====)\n'
            '= sauce hot sauce =\n'
            '= filling cutlet =\n'
            '(==== black bun ====)\n'
            '\n'
            'Price: 325'
        )
        with patch.object(burger, 'get_price', return_value=325):
            assert burger.get_receipt() == expected_receipt

from praktikum.ingredient import Ingredient
from unittest.mock import Mock

class TestBurger:

    def test_set_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        assert mock_ingredient in burger.ingredients

    def test_remove_ingredient(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert mock_ingredient not in burger.ingredients

    def test_move_ingredient(self, burger):
        ingredient1 = Mock(spec=Ingredient)
        ingredient2 = Mock(spec=Ingredient)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients[1] == ingredient1
        assert burger.ingredients[0] == ingredient2

    def test_get_price(self, burger, mock_bun, mock_ingredient):
        mock_bun.get_price.return_value = 10.0
        mock_ingredient.get_price.return_value = 5.0
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        expected_price = mock_bun.get_price() * 2 + mock_ingredient.get_price()
        assert burger.get_price() == expected_price

    def test_get_receipt(self, burger, mock_bun, mock_ingredient):
        mock_bun.get_price.return_value = 10.0
        mock_ingredient.get_price.return_value = 5.0
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        expected_receipt = (
            "(==== Sesame Bun ====)\n"
            "= filling Space glue =\n"
            "(==== Sesame Bun ====)\n"
            "\nPrice: 25.0"
        )
        assert burger.get_receipt() == expected_receipt
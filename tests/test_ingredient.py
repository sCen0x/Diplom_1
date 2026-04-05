import pytest
from helpers.user_data import BunData
from praktikum.ingredient import Ingredient

class TestIngredient:

    @pytest.mark.parametrize("ingredient", BunData.ingredients)
    def test_ingredient_price(self, ingredient):
        ing = Ingredient(ingredient["type"], ingredient["name"], ingredient["price"])
        assert ing.get_price() == ingredient["price"]

    @pytest.mark.parametrize("ingredient", BunData.ingredients)
    def test_ingredient_name(self, ingredient):
        ing = Ingredient(ingredient["type"], ingredient["name"], ingredient["price"])
        assert ing.get_name() == ingredient["name"]

    @pytest.mark.parametrize("ingredient", BunData.ingredients)
    def test_ingredient_type(self, ingredient):
        ing = Ingredient(ingredient["type"], ingredient["name"], ingredient["price"])
        assert ing.get_type() == ingredient["type"]
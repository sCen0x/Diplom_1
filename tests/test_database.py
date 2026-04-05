import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from helpers.helpers import Helpers
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from praktikum.database import Database

class TestDatabase:

    def test_available_buns(self, db):
        buns = db.available_buns()
        assert Helpers.check_list_of_type(buns, Bun)

    def test_available_ingredients(self, db):
        ingredients = db.available_ingredients()
        assert Helpers.check_list_of_type(ingredients, Ingredient)
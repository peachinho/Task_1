import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestIngredient:
    def test_get_name_returns_ingredient_name(self, sauce):
        assert sauce.get_name() == "Острый соус"

    def test_get_price_returns_ingredient_price(self, sauce):
        assert sauce.get_price() == 14.5

    @pytest.mark.parametrize("ingredient_type", [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
    def test_get_type_returns_ingredient_type(self, ingredient_type):
        ingredient = Ingredient(ingredient_type, "Томат", 40)

        assert ingredient.get_type() == ingredient_type

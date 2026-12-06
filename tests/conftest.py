from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.database import Database
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


@pytest.fixture
def bun():
    return Bun("Кунжутная булка", 125.5)


@pytest.fixture
def sauce():
    return Ingredient(INGREDIENT_TYPE_SAUCE, "Острый соус", 14.5)


@pytest.fixture
def database():
    return Database()


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def mock_bun():
    bun = Mock(spec=Bun)
    bun.get_name.return_value = "Кунжутная булка"
    bun.get_price.return_value = 125.5
    return bun


@pytest.fixture
def mock_sauce():
    sauce = Mock(spec=Ingredient)
    sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
    sauce.get_name.return_value = "Острый соус"
    sauce.get_price.return_value = 14.5
    return sauce


@pytest.fixture
def mock_filling():
    filling = Mock(spec=Ingredient)
    filling.get_type.return_value = INGREDIENT_TYPE_FILLING
    filling.get_name.return_value = "Котлета"
    filling.get_price.return_value = 62
    return filling

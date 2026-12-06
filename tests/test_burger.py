from unittest.mock import Mock

from praktikum.ingredient import Ingredient


class TestBurger:
    def test_set_buns_sets_selected_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        assert burger.bun is mock_bun

    def test_add_ingredient_appends_to_burger(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        assert burger.ingredients == [mock_sauce, mock_filling]

    def test_remove_ingredient_removes_selected_layer(self, burger, mock_sauce, mock_filling):
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        burger.remove_ingredient(0)

        assert burger.ingredients == [mock_filling]

    def test_move_ingredient_moves_last_layer_to_top(self, burger, mock_sauce, mock_filling):
        cheese = Mock(spec=Ingredient)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        burger.add_ingredient(cheese)

        burger.move_ingredient(2, 0)

        assert burger.ingredients == [cheese, mock_sauce, mock_filling]

    def test_get_price_without_ingredients_counts_two_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)

        assert burger.get_price() == 251

    def test_get_price_includes_all_ingredients(self, burger, mock_bun, mock_sauce, mock_filling):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        assert burger.get_price() == 327.5

    def test_get_receipt_lists_layers_and_total_price(
        self, burger, mock_bun, mock_sauce, mock_filling
    ):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)

        expected_receipt = (
            "(==== Кунжутная булка ====)\n"
            "= sauce Острый соус =\n"
            "= filling Котлета =\n"
            "(==== Кунжутная булка ====)\n\n"
            "Price: 327.5"
        )
        assert burger.get_receipt() == expected_receipt

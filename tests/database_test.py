import pytest
from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestDatabase:

    @pytest.fixture
    def database(self):
        return Database()

    def test_available_buns_returns_three_buns(self, database):
        buns = database.available_buns()
        assert len(buns) == 3

    def test_available_buns_are_bun_instances(self, database):
        buns = database.available_buns()
        assert all(isinstance(bun, Bun) for bun in buns)

    def test_first_bun_is_black_bun(self, database):
        buns = database.available_buns()
        assert (buns[0].get_name(), buns[0].get_price()) == ('black bun', 100)

    def test_second_bun_is_white_bun(self, database):
        buns = database.available_buns()
        assert (buns[1].get_name(), buns[1].get_price()) == ('white bun', 200)

    def test_third_bun_is_red_bun(self, database):
        buns = database.available_buns()
        assert (buns[2].get_name(), buns[2].get_price()) == ('red bun', 300)

    def test_available_ingredients_returns_six_ingredients(self, database):
        ingredients = database.available_ingredients()
        assert len(ingredients) == 6

    def test_available_ingredients_are_ingredient_instances(self, database):
        ingredients = database.available_ingredients()
        assert all(isinstance(ingredient, Ingredient) for ingredient in ingredients)

    def test_available_ingredients_contains_three_sauces(self, database):
        ingredients = database.available_ingredients()
        sauces = [i for i in ingredients if i.get_type() == 'SAUCE']
        assert len(sauces) == 3

    def test_available_ingredients_contains_three_fillings(self, database):
        ingredients = database.available_ingredients()
        fillings = [i for i in ingredients if i.get_type() == 'FILLING']
        assert len(fillings) == 3

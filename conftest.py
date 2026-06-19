import pytest
from unittest.mock import MagicMock
from praktikum.burger import Burger
from praktikum.database import Database

@pytest.fixture
def burger():
    return Burger()

@pytest.fixture
def mock_bun():
    return MagicMock()

@pytest.fixture
def mock_ingredient():
    return MagicMock()


@pytest.fixture
def database():
    return Database()
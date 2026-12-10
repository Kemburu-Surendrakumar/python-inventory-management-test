
import pytest

from inventory.product import Product
from inventory.stock import Inventory


def create_inventory():
    inventory = Inventory()
    inventory.add_product(
        Product("P101", "Laptop", 50000, 10)
    )
    return inventory


def test_add_product():
    inventory = create_inventory()

    assert inventory.get_stock("P101") == 10


def test_duplicate_product():
    inventory = create_inventory()

    with pytest.raises(ValueError):
        inventory.add_product(
            Product("P101", "Phone", 20000, 5)
        )


def test_add_stock():
    inventory = create_inventory()
    inventory.add_stock("P101", 5)

    assert inventory.get_stock("P101") == 15


def test_remove_stock():
    inventory = create_inventory()
    inventory.remove_stock("P101", 3)

    assert inventory.get_stock("P101") == 7


def test_remove_entire_stock():
    inventory = create_inventory()
    inventory.remove_stock("P101", 10)

    assert inventory.get_stock("P101") == 0


def test_remove_more_than_available():
    inventory = create_inventory()

    with pytest.raises(ValueError):
        inventory.remove_stock("P101", 15)

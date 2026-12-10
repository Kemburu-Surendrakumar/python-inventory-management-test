
import pytest

from inventory.product import Product


def test_create_product():
    product = Product("P101", "Laptop", 50000, 5)

    assert product.name == "Laptop"
    assert product.price == 50000
    assert product.quantity == 5


def test_negative_price():
    with pytest.raises(ValueError):
        Product("P102", "Phone", -100, 5)


def test_negative_quantity():
    with pytest.raises(ValueError):
        Product("P103", "Mouse", 500, -2)


def test_stock_value():
    product = Product("P104", "Keyboard", 1000, 4)

    assert product.get_stock_value() == 4000


import pytest

from inventory.product import Product
from inventory.order import (
    calculate_subtotal,
    calculate_order_total
)


def create_items():
    laptop = Product("P101", "Laptop", 1000, 10)
    mouse = Product("P102", "Mouse", 500, 10)

    return [
        (laptop, 2),
        (mouse, 1)
    ]


def test_calculate_subtotal():
    items = create_items()

    assert calculate_subtotal(items) == 2500


def test_order_without_discount():
    items = create_items()

    assert calculate_order_total(items) == 2500


def test_order_with_discount():
    items = create_items()

    assert calculate_order_total(
        items, discount_percent=10
    ) == 2250


def test_order_with_discount_and_tax():
    items = create_items()

    assert calculate_order_total(
        items,
        discount_percent=10,
        tax_percent=10
    ) == 2475


def test_invalid_discount():
    items = create_items()

    with pytest.raises(ValueError):
        calculate_order_total(items, discount_percent=110)


def test_zero_quantity():
    product = Product("P103", "Pen", 10, 5)

    with pytest.raises(ValueError):
        calculate_subtotal([(product, 0)])


from inventory.product import Product
from inventory.stock import Inventory
from inventory.order import calculate_order_total
from inventory.reports import (
    calculate_inventory_value,
    get_low_stock_products
)


def main():
    inventory = Inventory()

    laptop = Product("P101", "Laptop", 50000, 10)
    mouse = Product("P102", "Mouse", 500, 3)

    inventory.add_product(laptop)
    inventory.add_product(mouse)

    print("Available stock:")
    print(inventory.get_stock("P101"))

    order_items = [
        (laptop, 2),
        (mouse, 1)
    ]

    total = calculate_order_total(
        order_items,
        discount_percent=10,
        tax_percent=5
    )

    print("Order total:", total)

    products = list(inventory.products.values())

    print("Inventory value:",
          calculate_inventory_value(products))

    print("Low stock products:",
          get_low_stock_products(products))


if __name__ == "__main__":
    main()

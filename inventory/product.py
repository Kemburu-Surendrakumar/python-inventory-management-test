
class Product:
    def __init__(self, product_id, name, price, quantity):
        if price < 0:
            raise ValueError("Price cannot be negative")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def get_product_details(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity
        }

    def get_stock_value(self):
        return self.price * self.quantity

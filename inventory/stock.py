
class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        if product.product_id in self.products:
            raise ValueError("Product already exists")

        self.products[product.product_id] = product

    def add_stock(self, product_id, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if product_id not in self.products:
            raise ValueError("Product not found")

        self.products[product_id].quantity += quantity

    def remove_stock(self, product_id, quantity):
        if product_id not in self.products:
            raise ValueError("Product not found")

        product = self.products[product_id]

        # Intentional bug for testing:
        if quantity >= product.quantity:
            raise ValueError("Insufficient stock")

        product.quantity -= quantity

    def get_stock(self, product_id):
        if product_id not in self.products:
            raise ValueError("Product not found")

        return self.products[product_id].quantity

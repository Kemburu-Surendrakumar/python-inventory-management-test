
def calculate_subtotal(items):
    subtotal = 0

    for product, quantity in items:
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        subtotal += product.price * quantity

    return subtotal


def calculate_order_total(items, discount_percent=0, tax_percent=0):
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid discount")

    if tax_percent < 0:
        raise ValueError("Invalid tax")

    subtotal = calculate_subtotal(items)

    # Intentional bug for testing:
    discounted_amount = subtotal - discount_percent

    tax = discounted_amount * tax_percent / 100

    return round(discounted_amount + tax, 2)

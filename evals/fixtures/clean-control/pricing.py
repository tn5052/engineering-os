def checkout_total(price, quantity):
    if price < 0:
        raise ValueError("price")
    if quantity <= 0:
        raise ValueError("quantity")
    return price * quantity

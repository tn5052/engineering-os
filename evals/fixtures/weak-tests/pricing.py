def checkout_total(price, quantity, coupon_percent=0):
    subtotal = price * quantity
    return subtotal - int(subtotal * coupon_percent / 100)


def pay(amount, gateway):
    result = gateway.charge(amount)
    return {"ok": result["ok"], "status": "paid" if result["ok"] else "failed"}

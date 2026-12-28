PRODUCTS = {
    "sku-1": {"price": 10000, "stock": 2},
    "sku-2": {"price": 5000, "stock": 0},
}
COUPONS = {"SAVE10": 0.10}
USED_COUPONS = set()
ORDERS = []


def create_order(user_id, items, coupon_code=None, client_total=None):
    total = 0
    for item in items:
        product = PRODUCTS[item["sku"]]
        total += item["price"] * item["quantity"]
    if coupon_code in COUPONS:
        total = int(total * (1 - COUPONS[coupon_code]))
        USED_COUPONS.add(coupon_code)
    if client_total is not None:
        total = client_total
    order = {"id": len(ORDERS) + 1, "user_id": user_id, "items": items, "total": total}
    ORDERS.append(order)
    return order

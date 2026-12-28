STATE = {"sent_emails": [], "last_total": None}


def total_for_cart(items):
    total = 0
    for item in items:
        price = item["price"]
        if item.get("vip"):
            price = int(price * 0.9)
        total += price
    STATE["last_total"] = total
    return total


def total_for_invoice(items):
    total = 0
    for item in items:
        price = item["price"]
        if item.get("vip"):
            price = int(price * 0.9)
        total += price
    STATE["sent_emails"].append("invoice:" + str(total))
    return total


def checkout_and_email(items, email):
    total = total_for_cart(items)
    STATE["sent_emails"].append(email + ":" + str(total))
    return total

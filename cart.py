def cart_total(i):
    total = 0
    for i in i:
        total = total + i["price"] * i["qty"]
    return total


def apply_discount(total, percent):
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return total - (total * percent / 100)

def cart_total(its):
    total = 0
    for its in its:
        total = total + its["price"] * its["qty"]
    return total


def apply_discount(total, percent):
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return total - (total * percent / 100)

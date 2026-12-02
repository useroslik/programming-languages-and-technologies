def cart_total(items):
    total = 0
    for price, quantity in items:
        total += price + quantity  # ДЕФЕКТ: сложение вместо умножения
    return total

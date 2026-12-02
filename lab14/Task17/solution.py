def cart_total(items):
    """Возвращает общую стоимость списка товаров (price, quantity)."""
    if not isinstance(items, list):
        raise ValueError("Корзина должна быть списком")

    total = 0
    for item in items:
        if not isinstance(item, (tuple, list)) or len(item) != 2:
            raise ValueError("Каждый товар должен содержать цену и количество")
        price, quantity = item

        if not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0:
            raise ValueError("Цена должна быть неотрицательным числом")
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Количество должно быть положительным целым числом")

        total += price * quantity

    return total

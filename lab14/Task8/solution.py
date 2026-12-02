def calculate(a, b, operation):
    """Выполняет одну из операций +, -, *, /."""
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise ValueError("Первый операнд должен быть числом")
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise ValueError("Второй операнд должен быть числом")

    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        if b == 0:
            raise ValueError("Деление на ноль запрещено")
        return a / b
    raise ValueError("Неизвестная операция")

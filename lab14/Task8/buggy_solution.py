def calculate(a, b, operation):
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        return a * b  # ДЕФЕКТ: вместо деления выполняется умножение
    raise ValueError("Неизвестная операция")

def celsius_to_fahrenheit(celsius):
    if not isinstance(celsius, (int, float)) or isinstance(celsius, bool):
        raise ValueError("Температура должна быть числом")
    return celsius * 5 / 9 + 32  # ДЕФЕКТ: неверный коэффициент

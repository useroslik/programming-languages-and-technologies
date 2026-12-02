def celsius_to_fahrenheit(celsius):
    """Переводит температуру из градусов Цельсия в Фаренгейты."""
    if not isinstance(celsius, (int, float)) or isinstance(celsius, bool):
        raise ValueError("Температура должна быть числом")
    return celsius * 9 / 5 + 32

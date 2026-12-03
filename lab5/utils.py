# utils.py - допоміжні функції (безпечний ввід)


def ask_int(text, min_value, max_value):
    """Питає число, поки користувач не введе правильне."""
    while True:
        try:
            value = int(input(text))
            if value < min_value or value > max_value:
                raise ValueError
            return value
        except ValueError:
            print("Помилка! Введи число від", min_value, "до", max_value)

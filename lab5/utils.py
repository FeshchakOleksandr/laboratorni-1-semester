# utils.py - безпечний ввід числа


def ask_int(text, min_value, max_value):
    while True:
        try:
            number = int(input(text))
            if number < min_value or number > max_value:
                raise ValueError
            return number
        except ValueError:
            print("Введи число від", min_value, "до", max_value)

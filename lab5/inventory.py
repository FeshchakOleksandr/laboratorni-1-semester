# inventory.py - робота з інвентарем
# Інвентар - це список слотів, слот - це [назва, кількість]
# Приклад: [["Корінь місяця", 25], ["Мох туману", 3]]


def add_item(inventory, name, count, max_slots, stack):
    """Додає предмет. Повертає, скільки штук НЕ влізло."""
    try:
        # спочатку доповнюємо слоти, де цей предмет уже є
        for slot in inventory:
            if slot[0] == name and count > 0:
                put = min(stack - slot[1], count)
                slot[1] += put
                count -= put
        # потім беремо нові слоти
        while count > 0 and len(inventory) < max_slots:
            put = min(stack, count)
            inventory.append([name, put])
            count -= put
    except (TypeError, IndexError):
        print("Помилка інвентаря!")
    return count


def count_item(inventory, name):
    """Скільки штук предмета в інвентарі."""
    total = 0
    try:
        for slot in inventory:
            if slot[0] == name:
                total += slot[1]
    except (TypeError, IndexError):
        print("Помилка інвентаря!")
    return total


def remove_item(inventory, name, count):
    """Забирає предмет з інвентаря."""
    try:
        for slot in inventory[:]:
            if slot[0] == name and count > 0:
                take = min(slot[1], count)
                slot[1] -= take
                count -= take
                if slot[1] == 0:
                    inventory.remove(slot)
    except (TypeError, IndexError, ValueError):
        print("Помилка інвентаря!")


def show_inventory(inventory, title, max_slots):
    """Показує інвентар."""
    print("---", title, len(inventory), "/", max_slots, "слотів ---")
    try:
        if len(inventory) == 0:
            print("  порожньо")
        for slot in inventory:
            print("  ", slot[0], "x", slot[1])
    except (TypeError, IndexError):
        print("Помилка показу інвентаря!")

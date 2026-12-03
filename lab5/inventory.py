# inventory.py - функції для роботи з інвентарем
# Інвентар - це список слотів, а слот - це список [назва, кількість]
# Приклад: [["Корінь місяця", 25], ["Мох туману", 3]]


def add_item(inventory, name, count, max_slots, stack_size):
    """Додає предмет в інвентар. Повертає, скільки штук НЕ влізло."""
    try:
        # 1) спочатку дозаповнюємо слоти, де вже є такий предмет
        for slot in inventory:
            if slot[0] == name and count > 0:
                free = stack_size - slot[1]
                put = min(free, count)
                slot[1] += put
                count -= put

        # 2) потім займаємо нові слоти, поки є місце
        while count > 0 and len(inventory) < max_slots:
            put = min(stack_size, count)
            inventory.append([name, put])
            count -= put
    except (TypeError, IndexError):
        print("Помилка інвентаря!")
    return count


def count_item(inventory, name):
    """Скільки всього штук предмета в інвентарі."""
    total = 0
    try:
        for slot in inventory:
            if slot[0] == name:
                total += slot[1]
    except (TypeError, IndexError):
        print("Помилка інвентаря!")
    return total


def remove_item(inventory, name, count):
    """Забирає предмет з інвентаря. Повертає True, якщо вдалося."""
    try:
        if count_item(inventory, name) < count:
            return False
        for slot in inventory[:]:          # [:] - копія списку
            if slot[0] == name and count > 0:
                take = min(slot[1], count)
                slot[1] -= take
                count -= take
                if slot[1] == 0:           # порожній слот прибираємо
                    inventory.remove(slot)
        return True
    except (TypeError, IndexError, ValueError):
        print("Помилка інвентаря!")
        return False


def show_inventory(inventory, title, max_slots):
    """Показує вміст інвентаря."""
    try:
        print("---", title, "(" + str(len(inventory)) + "/" + str(max_slots) + " слотів) ---")
        if len(inventory) == 0:
            print("  порожньо")
        for i in range(len(inventory)):
            print(" ", i + 1, ".", inventory[i][0], "x" + str(inventory[i][1]))
    except (TypeError, IndexError):
        print("Помилка показу інвентаря!")

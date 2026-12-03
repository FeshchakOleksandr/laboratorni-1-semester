# actions.py - дії гравця: варити, купувати, продавати
from data import ingredients, potions, ING_SLOTS, ING_STACK, POTION_SLOTS, POTION_STACK
from inventory import add_item, count_item, remove_item
from utils import ask_int


def craft(player):
    """Варить зілля. Повертає True, якщо зварили."""
    try:
        # шукаємо зілля, для яких є обидва інгредієнти
        can = []
        for name in potions:
            ok = True
            for ing in potions[name]["recipe"]:
                if count_item(player["ingredients"], ing) == 0:
                    ok = False
            if ok:
                can.append(name)

        if len(can) == 0:
            print("З твоїх інгредієнтів нічого не зварити.")
            return False

        for i in range(len(can)):
            print(i + 1, ".", can[i], "- ціна", potions[can[i]]["price"])
        number = ask_int("Номер зілля (0 - назад): ", 0, len(can))
        if number == 0:
            return False

        name = can[number - 1]
        # спочатку кладемо зілля, щоб не втратити інгредієнти, якщо немає місця
        left = add_item(player["potions"], name, 1, POTION_SLOTS, POTION_STACK)
        if left > 0:
            print("Інвентар зілля повний! Продай зілля.")
            return False
        for ing in potions[name]["recipe"]:
            remove_item(player["ingredients"], ing, 1)
        print("Ти зварив:", name)
        return True
    except KeyError:
        print("Помилка рецепта!")
        return False


def buy(player):
    """Купує інгредієнт (пошук за частиною назви)."""
    try:
        text = input("Частина назви інгредієнта (напр. 'корінь'): ").strip().lower()
        found = []
        for name in ingredients:
            if text in name.lower():
                found.append(name)
        found = found[:15]
        if text == "" or len(found) == 0:
            print("Нічого не знайдено.")
            return

        for i in range(len(found)):
            print(i + 1, ".", found[i], "-", ingredients[found[i]], "золота")
        number = ask_int("Номер (0 - назад): ", 0, len(found))
        if number == 0:
            return

        name = found[number - 1]
        price = ingredients[name]
        max_can = player["gold"] // price
        if max_can == 0:
            print("Не вистачає золота!")
            return
        amount = ask_int("Скільки купити (0 - назад, максимум " + str(max_can) + "): ", 0, max_can)

        left = add_item(player["ingredients"], name, amount, ING_SLOTS, ING_STACK)
        bought = amount - left
        player["gold"] -= bought * price
        print("Куплено:", name, "x", bought)
    except KeyError:
        print("Такого інгредієнта немає!")


def sell(player):
    """Продає всі зілля."""
    try:
        total = 0
        for slot in player["potions"]:
            total += potions[slot[0]]["price"] * slot[1]
        player["gold"] += total
        player["potions"].clear()
        print("Продано зілля на", total, "золота.")
    except (KeyError, IndexError, TypeError):
        print("Помилка продажу!")

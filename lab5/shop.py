# shop.py - купівля інгредієнтів та продаж зілля
from config import INGREDIENT_SLOTS, INGREDIENT_STACK
from data import INGREDIENTS, POTIONS
from inventory import add_item
from utils import ask_int


def buy_ingredient(player):
    """Купівля інгредієнта: шукаємо за частиною назви."""
    try:
        text = input("Введи частину назви інгредієнта (напр. 'корінь'): ").strip().lower()
        if text == "":
            print("Ти нічого не ввів.")
            return

        found = []
        for name in INGREDIENTS:
            if text in name.lower():
                found.append(name)

        if len(found) == 0:
            print("Нічого не знайдено.")
            return

        found = found[:15]    # показуємо максимум 15 штук
        for i in range(len(found)):
            print(i + 1, ".", found[i], "-", INGREDIENTS[found[i]], "золота")

        number = ask_int("Номер інгредієнта (0 - скасувати): ", 0, len(found))
        if number == 0:
            return

        name = found[number - 1]
        price = INGREDIENTS[name]
        max_can = player["gold"] // price
        if max_can == 0:
            print("Не вистачає золота!")
            return

        amount = ask_int("Скільки купити (1-" + str(max_can) + ", 0 - скасувати): ", 0, max_can)
        if amount == 0:
            return

        left = add_item(player["ingredients"], name, amount, INGREDIENT_SLOTS, INGREDIENT_STACK)
        bought = amount - left          # left - те, що не влізло
        player["gold"] -= bought * price
        print("Куплено:", name, "x" + str(bought))
        if left > 0:
            print("Не вистачило місця для", left, "шт.")
    except KeyError:
        print("Помилка: такого інгредієнта немає!")


def sell_potions(player):
    """Продає всі зілля з інвентаря."""
    try:
        total = 0
        for slot in player["potions"]:
            total += POTIONS[slot[0]]["price"] * slot[1]

        if total == 0:
            print("Тобі нічого продавати.")
            return

        player["gold"] += total
        player["potions"].clear()
        print("Ти продав усі зілля і заробив", total, "золота.")
    except (KeyError, IndexError, TypeError):
        print("Помилка під час продажу!")

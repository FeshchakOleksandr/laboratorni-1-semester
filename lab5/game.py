# game.py - головний файл. Запускати саме його: python game.py
import random

from alchemy import craft_potion, get_craftable
from config import (CRAFTS_PER_DAY, DAILY_INGREDIENTS, GOAL_GOLD,
                    INGREDIENT_SLOTS, INGREDIENT_STACK, MAX_DAYS,
                    POTION_SLOTS, START_GOLD)
from data import INGREDIENTS, POTIONS
from inventory import add_item, show_inventory
from shop import buy_ingredient, sell_potions
from utils import ask_int


def give_daily_ingredients(player):
    """Щодня видає випадкові інгредієнти."""
    try:
        names = list(INGREDIENTS)
        print("Ранкова доставка інгредієнтів:")
        for i in range(DAILY_INGREDIENTS):
            name = random.choice(names)
            left = add_item(player["ingredients"], name, 1, INGREDIENT_SLOTS, INGREDIENT_STACK)
            if left > 0:
                print("  немає місця для:", name)
            else:
                print("  +", name)
    except IndexError:
        print("Помилка видачі інгредієнтів!")


def show_status(player):
    print()
    print("=== День", player["day"], "з", MAX_DAYS, "| Золото:", player["gold"], "/", GOAL_GOLD, "===")


def show_recipes():
    """Книга рецептів - усі 50 зілль."""
    try:
        for name in POTIONS:
            print(name, "(ціна", POTIONS[name]["price"], ") =", ", ".join(POTIONS[name]["recipe"]))
    except KeyError:
        print("Помилка в книзі рецептів!")


def craft_menu(player):
    """Показує зілля, які можна зварити. Повертає True, якщо зварили."""
    craftable = get_craftable(player)
    if len(craftable) == 0:
        print("З твоїх інгредієнтів нічого не зварити. Купи їх у магазині або перевір рецепти.")
        return False

    for i in range(len(craftable)):
        print(i + 1, ".", craftable[i], "(ціна продажу", POTIONS[craftable[i]]["price"], ")")

    number = ask_int("Номер зілля (0 - назад): ", 0, len(craftable))
    if number == 0:
        return False
    return craft_potion(player, craftable[number - 1])


def play_day(player):
    """Один ігровий день: меню дій, в кінці - продаж зілля."""
    crafts_left = CRAFTS_PER_DAY
    while True:
        show_status(player)
        print("Варінь залишилось:", crafts_left)
        print("1 - Інвентар")
        print("2 - Книга рецептів")
        print("3 - Зварити зілля")
        print("4 - Купити інгредієнти")
        print("5 - Закінчити день")
        choice = ask_int("Твій вибір: ", 1, 5)

        if choice == 1:
            show_inventory(player["ingredients"], "Інгредієнти", INGREDIENT_SLOTS)
            show_inventory(player["potions"], "Зілля", POTION_SLOTS)
        elif choice == 2:
            show_recipes()
        elif choice == 3:
            if crafts_left == 0:
                print("Ти втомився, на сьогодні досить варити!")
            elif craft_menu(player):
                crafts_left -= 1
        elif choice == 4:
            buy_ingredient(player)
        elif choice == 5:
            break

    # кінець дня - можна продати зілля
    show_inventory(player["potions"], "Зілля", POTION_SLOTS)
    answer = ask_int("1 - продати всі зілля, 2 - залишити: ", 1, 2)
    if answer == 1:
        sell_potions(player)


def check_end(player):
    """Перевіряє кінець гри. Повертає True, якщо гра закінчилась."""
    min_price = min(INGREDIENTS.values())
    if player["gold"] >= GOAL_GOLD:
        print()
        print("ПЕРЕМОГА! Ти назбирав", player["gold"], "золота і став Великим Алхіміком королівства!")
        return True
    if player["day"] >= MAX_DAYS:
        print()
        print("ПРОГРАШ! Минуло", MAX_DAYS, "днів, а ти назбирав лише", player["gold"],
              "золота. Гільдія алхіміків виганяє тебе.")
        return True
    if player["gold"] < min_price and len(player["ingredients"]) == 0 and len(player["potions"]) == 0:
        print()
        print("ПРОГРАШ! Ти збанкрутував: немає ні золота, ні інгредієнтів, ні зілля.")
        return True
    return False


def main():
    player = {
        "gold": START_GOLD,
        "day": 1,
        "ingredients": [],    # інвентар інгредієнтів
        "potions": [],        # інвентар зілля
    }

    print("Ти - алхімік. Назбирай", GOAL_GOLD, "золота за", MAX_DAYS, "днів!")

    try:
        while True:
            give_daily_ingredients(player)
            play_day(player)
            if check_end(player):
                break
            player["day"] += 1
    except (KeyboardInterrupt, EOFError):
        print()
        print("Гру перервано.")


main()

# alchemy.py - варіння зілля
from config import POTION_SLOTS, POTION_STACK
from data import POTIONS
from inventory import add_item, count_item, remove_item


def can_craft(player, potion_name):
    """Перевіряє, чи є всі інгредієнти для зілля."""
    try:
        for ingredient in POTIONS[potion_name]["recipe"]:
            if count_item(player["ingredients"], ingredient) < 1:
                return False
        return True
    except KeyError:
        return False


def get_craftable(player):
    """Список зілль, які можна зварити просто зараз."""
    result = []
    for name in POTIONS:
        if can_craft(player, name):
            result.append(name)
    return result


def craft_potion(player, potion_name):
    """Варить зілля. Повертає True, якщо вийшло."""
    try:
        if not can_craft(player, potion_name):
            print("Не вистачає інгредієнтів!")
            return False

        # спочатку кладемо зілля в інвентар - якщо немає місця, нічого не витрачаємо
        left = add_item(player["potions"], potion_name, 1, POTION_SLOTS, POTION_STACK)
        if left > 0:
            print("Інвентар зілля повний! Спочатку продай зілля.")
            return False

        for ingredient in POTIONS[potion_name]["recipe"]:
            remove_item(player["ingredients"], ingredient, 1)

        print("Ти зварив:", potion_name)
        return True
    except KeyError:
        print("Такого зілля не існує!")
        return False

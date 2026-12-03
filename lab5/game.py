# game.py - головний файл. Запуск: python game.py
import random

from actions import buy, craft, sell
from data import GOAL, ING_SLOTS, ING_STACK, MAX_DAYS, POTION_SLOTS, ingredients, potions
from inventory import add_item, show_inventory
from utils import ask_int

# усе про гравця зберігаємо в одному словнику
player = {"gold": 100, "ingredients": [], "potions": []}

print("Ти алхімік. Назбирай", GOAL, "золота за", MAX_DAYS, "днів!")

try:
    for day in range(1, MAX_DAYS + 1):
        print()
        print("=== День", day, "з", MAX_DAYS, "| Золото:", player["gold"], "/", GOAL, "===")

        # щодня видаємо 5 випадкових інгредієнтів
        for i in range(5):
            name = random.choice(list(ingredients))
            left = add_item(player["ingredients"], name, 1, ING_SLOTS, ING_STACK)
            if left == 0:
                print("Отримано:", name)
            else:
                print("Немає місця для:", name)

        crafts_left = 3   # можна зварити 3 зілля на день
        while True:
            print()
            print("Варінь залишилось:", crafts_left)
            print("1 - Інвентар")
            print("2 - Рецепти")
            print("3 - Зварити зілля")
            print("4 - Купити інгредієнти")
            print("5 - Закінчити день")
            choice = ask_int("Вибір: ", 1, 5)

            if choice == 1:
                show_inventory(player["ingredients"], "Інгредієнти", ING_SLOTS)
                show_inventory(player["potions"], "Зілля", POTION_SLOTS)
            elif choice == 2:
                for name in potions:
                    print(name, "(ціна", potions[name]["price"], ") =", potions[name]["recipe"][0], "+", potions[name]["recipe"][1])
            elif choice == 3:
                if crafts_left == 0:
                    print("На сьогодні досить варити!")
                elif craft(player):
                    crafts_left -= 1
            elif choice == 4:
                buy(player)
            else:
                break

        # кінець дня - продаємо зілля
        sell(player)

        if player["gold"] >= GOAL:
            break
except (KeyboardInterrupt, EOFError):
    print("\nГру перервано.")

# кінцівка
if player["gold"] >= GOAL:
    print("ПЕРЕМОГА! Ти став Великим Алхіміком королівства!")
else:
    print("ПРОГРАШ! Гільдія алхіміків виганяє тебе.")

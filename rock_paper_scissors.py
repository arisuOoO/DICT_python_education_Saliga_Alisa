import random

# --- Вітання та ім'я користувача ---
user_name = input("Enter your name: ")
print(f"Hello, {user_name}")

# --- Зчитування рейтингів з файлу ---
user_score = 0
try:
    with open("rating.txt", "r") as f:
        for line in f:
            name, score = line.split()
            if name == user_name:
                user_score = int(score)
                break
except FileNotFoundError:
    user_score = 0

# --- Зчитування списку опцій ---
user_options_input = input()
if user_options_input.strip() == "":
    options = ["rock", "paper", "scissors"]
else:
    options = user_options_input.strip().split(",")

print("Okay, let's start.")


# --- Функція для визначення виграшів ---
def get_losing_options(option_list):
    """Повертає словник: ключ = опція, значення = список опцій, які перемагають її"""
    n = len(option_list)
    losing_dict = {}
    for i, opt in enumerate(option_list):
        rotated = option_list[i + 1:] + option_list[:i]
        half = len(rotated) // 2
        # Перші половина переможець над opt, друга половина програє opt
        losing_dict[opt] = rotated[:half]
    return losing_dict


# Створюємо словник опцій, які перемагають кожну опцію
losing_options = get_losing_options(options)

# --- Основний цикл гри ---
while True:
    user_choice = input()

    if user_choice == "!exit":
        print("Bye!")
        break
    elif user_choice == "!rating":
        print(f"Your rating: {user_score}")
    elif user_choice in options:
        computer_choice = random.choice(options)

        if computer_choice == user_choice:
            print(f"There is a draw ({computer_choice})")
            user_score += 50
        elif computer_choice in losing_options[user_choice]:
            # Користувач перемагає
            print(f"Well done. The computer chose {computer_choice} and failed")
            user_score += 100
        else:
            # Комп'ютер перемагає
            print(f"Sorry, but the computer chose {computer_choice}")
    else:
        print("Invalid input")
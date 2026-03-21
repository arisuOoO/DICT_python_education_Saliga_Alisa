import random

def get_user_int(prompt):
    """Функція безпечного введення числа з перевіркою формату"""
    while True:
        user_input = input(prompt)
        try:
            return int(user_input)
        except ValueError:
            print("Incorrect format.")

def generate_level1_question():
    """Питання рівня 1: прості операції +, -, *"""
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    operation = random.choice(["+", "-", "*"])
    print(f"{a} {operation} {b}")
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    else:
        return a * b

def generate_level2_question():
    """Питання рівня 2: квадрати чисел від 11 до 29"""
    a = random.randint(11, 29)
    print(a)
    return a * a

def arithmetic_test(level):
    score = 0
    for i in range(5):
        if level == 1:
            correct_answer = generate_level1_question()
        else:
            correct_answer = generate_level2_question()

        user_answer = get_user_int("> ")

        if user_answer == correct_answer:
            print("Right!")
            score += 1
        else:
            print("Wrong!")
    print(f"Your mark is {score}/5.")
    return score

# Вибір рівня складності
while True:
    print("Which level do you want? Enter a number:")
    print("1 - simple operations with numbers 2-9")
    print("2 - integral squares of 11-29")
    level_input = input("> ")
    if level_input in ["1", "2"]:
        level = int(level_input)
        break
    else:
        print("Incorrect format.")

# Запуск тесту
score = arithmetic_test(level)

# Збереження результату
save_input = input("Would you like to save your result to the file? Enter yes or no.\n> ")
if save_input.lower() in ["yes", "y"]:
    name = input("What is your name?\n> ")
    level_desc = "simple operations with numbers 2-9" if level == 1 else "integral squares of 11-29"
    with open("results.txt", "a") as file:
        file.write(f"{name}: {score}/5 in level {level} ({level_desc})\n")
    print('The results are saved in "results.txt".')
else:
    print("Result not saved. Exiting the program.")
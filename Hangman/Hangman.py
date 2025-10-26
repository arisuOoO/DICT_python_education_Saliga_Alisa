# HANGMAN — фінальна версія (етапи 1–8)

import random

def play_game():
    words = ['python', 'java', 'javascript', 'php']
    secret_word = random.choice(words)
    hidden_word = "-" * len(secret_word)
    guessed_letters = set()
    lives = 8

    while lives > 0:
        print(hidden_word)
        guess = input("Input a letter: > ")

        # 🔹 Перевірка — одна літера
        if len(guess) != 1:
            print("You should input a single letter")
            continue

        # 🔹 Перевірка — маленька англійська літера
        if not guess.isalpha() or not guess.islower():
            print("Please enter a lowercase English letter")
            continue

        # 🔹 Перевірка — літера вже була
        if guess in guessed_letters:
            print("You've already guessed this letter")
            continue

        guessed_letters.add(guess)

        # 🔹 Якщо літера є у слові
        if guess in secret_word:
            new_hidden = ""
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    new_hidden += guess
                else:
                    new_hidden += hidden_word[i]
            hidden_word = new_hidden
        else:
            print("That letter doesn't appear in the word")
            lives -= 1

        # 🔹 Перевірка на перемогу
        if hidden_word == secret_word:
            print(f"You guessed the word {secret_word}!")
            print("You survived!")
            return

    print("You lost!")


# 🔸 Меню гри
print("HANGMAN")

while True:
    command = input('Type "play" to play the game, "exit" to quit: > ')
    if command == "play":
        play_game()
    elif command == "exit":
        break
    else:
        continue

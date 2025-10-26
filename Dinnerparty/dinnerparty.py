# dinnerparty.py
import random

# Етап 1: додавання друзів
num_friends = int(input("Enter the number of friends joining (including you):\n> "))

if num_friends <= 0:
    print("No one is joining for the party")
else:
    friends = {}
    print("Enter the name of every friend (including you), each on a new line:")
    for _ in range(num_friends):
        name = input("> ")
        friends[name] = 0  # Початкове значення витрат = 0

    # Етап 2: введення загальної суми
    total_amount = float(input("Enter the total amount:\n> "))

    # Етап 3: вибір щасливчика
    lucky_feature = input('Do you want to use the "Who is lucky?" feature? Write Yes/No:\n> ')

    if lucky_feature == "Yes":
        lucky_one = random.choice(list(friends.keys()))
        print(f"{lucky_one} is the lucky one!")
        # Етап 4: перерахунок суми з урахуванням щасливчика
        split_amount = round(total_amount / (num_friends - 1), 2)
        for name in friends:
            if name == lucky_one:
                friends[name] = 0
            else:
                friends[name] = split_amount
    else:
        print("No one is going to be lucky")
        split_amount = round(total_amount / num_friends, 2)
        for name in friends:
            friends[name] = split_amount

    print(friends)

import random

while True:
    pencils_input = input("How many pencils would you like to use:\n> ")
    if not pencils_input.isdigit():
        print("The number of pencils should be numeric")
        continue
    pencils = int(pencils_input)
    if pencils <= 0:
        print("The number of pencils should be positive")
        continue
    break

players = ["John", "Jack"]
while True:
    first_player = input(f"Who will be the first ({players[0]}, {players[1]}):\n> ")
    if first_player not in players:
        print(f"Choose between '{players[0]}' and '{players[1]}'")
        continue
    break

current_player = first_player
other_player = players[1] if current_player == players[0] else players[0]

def bot_move(pencils_left):
    if pencils_left % 4 == 0:
        take = 3
    elif pencils_left % 4 == 3:
        take = 2
    elif pencils_left % 4 == 2:
        take = 1
    else:
        take = random.randint(1, min(3, pencils_left))
    return take

while pencils > 0:
    print("|" * pencils)
    print(f"{current_player}'s turn!")

    if current_player == "Jack":
        take = bot_move(pencils)
        print(take)
    else:
        while True:
            move = input("> ")
            if not move.isdigit():
                print("Possible values: '1', '2' or '3'")
                continue
            take = int(move)
            if take < 1 or take > 3:
                print("Possible values: '1', '2' or '3'")
                continue
            if take > pencils:
                print("Too many pencils were taken")
                continue
            break

    pencils -= take

    if pencils == 0:
        print(f"{other_player} won!")
        break

    current_player, other_player = other_player, current_player

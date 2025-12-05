def print_grid(field):
    print("---------")
    for row in field:
        print(f"| {row[0]} {row[1]} {row[2]} |")
    print("---------")


def check_winner(field):
    lines = []

    for r in field:
        lines.append(r)

    for c in range(3):
        lines.append([field[0][c], field[1][c], field[2][c]])

    lines.append([field[0][0], field[1][1], field[2][2]])
    lines.append([field[0][2], field[1][1], field[2][0]])

    if ["X", "X", "X"] in lines:
        return "X"
    if ["0", "0", "0"] in lines:
        return "0"
    return None


def is_draw(field):
    return all(cell != "_" for row in field for cell in row)



field = [
    ["_", "_", "_"],
    ["_", "_", "_"],
    ["_", "_", "_"]
]

print_grid(field)

current_player = "X"

while True:
    coords = input("Enter the coordinates: ").split()

    if len(coords) != 2 or not (coords[0].isdigit() and coords[1].isdigit()):
        print("You should enter numbers!")
        continue

    x, y = map(int, coords)

    if not (1 <= x <= 3 and 1 <= y <= 3):
        print("Coordinates should be from 1 to 3!")
        continue

    if field[y - 1][x - 1] != "_":
        print("This cell is occupied! Choose another one!")
        continue

    field[y - 1][x - 1] = current_player

    print_grid(field)

    win = check_winner(field)
    if win == "X":
        print("X wins")
        break
    if win == "0":
        print("0 wins")
        break

    if is_draw(field):
        print("Draw")
        break

    current_player = "0" if current_player == "X" else "X"

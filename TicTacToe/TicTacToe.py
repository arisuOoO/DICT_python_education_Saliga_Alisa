def print_grid(field):
    print("---------")
    for row in field:
        print(f"| {row[0]} {row[1]} {row[2]} |")
    print("---------")


def check_winner(field):
    lines = []

    # рядки
    for r in field:
        lines.append(r)

    # стовпці
    for c in range(3):
        lines.append([field[0][c], field[1][c], field[2][c]])

    # діагоналі
    lines.append([field[0][0], field[1][1], field[2][2]])
    lines.append([field[0][2], field[1][1], field[2][0]])

    if ["X", "X", "X"] in lines:
        return "X"
    if ["0", "0", "0"] in lines:
        return "0"
    return None


def is_draw(field):
    return all(cell != "_" for row in field for cell in row)


# ===== ЕТАП 5: повна гра =====

# Створюємо порожнє поле
field = [
    ["_", "_", "_"],
    ["_", "_", "_"],
    ["_", "_", "_"]
]

print_grid(field)

current_player = "X"   # перший гравець

while True:
    coords = input("Enter the coordinates: ").split()

    # Перевірка: чи числа
    if len(coords) != 2 or not (coords[0].isdigit() and coords[1].isdigit()):
        print("You should enter numbers!")
        continue

    x, y = map(int, coords)

    # Перевірка діапазону
    if not (1 <= x <= 3 and 1 <= y <= 3):
        print("Coordinates should be from 1 to 3!")
        continue

    # Перевірка зайнятості
    if field[y - 1][x - 1] != "_":
        print("This cell is occupied! Choose another one!")
        continue

    # Робимо хід
    field[y - 1][x - 1] = current_player

    print_grid(field)

    # Перевіряємо перемогу
    win = check_winner(field)
    if win == "X":
        print("X wins")
        break
    if win == "0":
        print("0 wins")
        break

    # Перевіряємо нічию
    if is_draw(field):
        print("Draw")
        break

    # Змінюємо гравця
    current_player = "0" if current_player == "X" else "X"

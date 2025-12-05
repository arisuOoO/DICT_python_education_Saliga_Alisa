def read_matrix(n=None, m=None):
    if n is None or m is None:
        n, m = map(int, input().split())
    matrix = []
    for _ in range(n):
        row = list(map(float, input().split()))
        if len(row) != m:
            raise ValueError("Неправильна кількість елементів у рядку")
        matrix.append(row)
    return matrix, n, m


def print_matrix(matrix):
    for row in matrix:
        print(" ".join(str(int(x)) if x.is_integer() else f"{x:.2f}" for x in row))


def add_matrices():
    n1, m1 = map(int, input("Enter size of first matrix: > ").split())
    print("Enter first matrix:")
    mat1, _, _ = read_matrix(n1, m1)

    n2, m2 = map(int, input("Enter size of second matrix: > ").split())
    print("Enter second matrix:")
    mat2, _, _ = read_matrix(n2, m2)

    if n1 != n2 or m1 != m2:
        print("The operation cannot be performed.")
        return

    result = [[mat1[i][j] + mat2[i][j] for j in range(m1)] for i in range(n1)]
    print("The result is:")
    print_matrix(result)


def multiply_matrix_by_constant():
    n, m = map(int, input("Enter size of matrix: > ").split())
    print("Enter matrix:")
    matrix, _, _ = read_matrix(n, m)
    k = float(input("Enter constant: > "))
    result = [[element * k for element in row] for row in matrix]
    print("The result is:")
    print_matrix(result)


def multiply_matrices():
    n1, m1 = map(int, input("Enter size of first matrix: > ").split())
    print("Enter first matrix:")
    mat1, _, _ = read_matrix(n1, m1)

    n2, m2 = map(int, input("Enter size of second matrix: > ").split())
    print("Enter second matrix:")
    mat2, _, _ = read_matrix(n2, m2)

    if m1 != n2:
        print("The operation cannot be performed.")
        return

    result = [[0 for _ in range(m2)] for _ in range(n1)]
    for i in range(n1):
        for j in range(m2):
            for k in range(m1):
                result[i][j] += mat1[i][k] * mat2[k][j]

    print("The result is:")
    print_matrix(result)


def transpose_matrix():
    print("1. Main diagonal")
    print("2. Side diagonal")
    print("3. Vertical line")
    print("4. Horizontal line")
    choice = input("Your choice: > ")

    n, m = map(int, input("Enter matrix size: > ").split())
    print("Enter matrix:")
    mat, _, _ = read_matrix(n, m)

    result = []

    if choice == "1":  # Main diagonal
        result = [[mat[j][i] for j in range(n)] for i in range(m)]
    elif choice == "2":  # Side diagonal
        result = [[mat[n - 1 - j][m - 1 - i] for j in range(n)] for i in range(m)]
    elif choice == "3":  # Vertical line
        result = [row[::-1] for row in mat]
    elif choice == "4":  # Horizontal line
        result = mat[::-1]
    else:
        print("Invalid choice.")
        return

    print("The result is:")
    print_matrix(result)


def determinant(matrix):
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    det = 0
    for c in range(n):
        minor = [row[:c] + row[c + 1:] for row in matrix[1:]]
        det += ((-1) ** c) * matrix[0][c] * determinant(minor)
    return det


def calculate_determinant():
    n, m = map(int, input("Enter matrix size: > ").split())
    if n != m:
        print("The operation cannot be performed.")
        return
    print("Enter matrix:")
    mat, _, _ = read_matrix(n, m)
    det = determinant(mat)
    print("The result is:")
    if det.is_integer():
        print(int(det))
    else:
        print(det)


def inverse_matrix():
    n, m = map(int, input("Enter matrix size: > ").split())
    if n != m:
        print("This matrix doesn't have an inverse.")
        return
    print("Enter matrix:")
    mat, _, _ = read_matrix(n, m)
    det = determinant(mat)
    if det == 0:
        print("This matrix doesn't have an inverse.")
        return

    # Обчислення оберненої через матрицю кофакторів
    def minor(matrix, i, j):
        return [row[:j] + row[j + 1:] for k, row in enumerate(matrix) if k != i]

    cofactors = []
    for i in range(n):
        cofactor_row = []
        for j in range(n):
            sign = (-1) ** (i + j)
            cofactor_det = determinant(minor(mat, i, j))
            cofactor_row.append(sign * cofactor_det)
        cofactors.append(cofactor_row)

    # Транспонування матриці кофакторів
    cofactors_T = [[cofactors[j][i] for j in range(n)] for i in range(n)]

    # Ділення на визначник
    inverse = [[cofactors_T[i][j] / det for j in range(n)] for i in range(n)]

    print("The result is:")
    print_matrix(inverse)


def main():
    while True:
        print("1. Add matrices")
        print("2. Multiply matrix by a constant")
        print("3. Multiply matrices")
        print("4. Transpose matrix")
        print("5. Calculate a determinant")
        print("6. Inverse matrix")
        print("0. Exit")
        choice = input("Your choice: > ")

        if choice == "1":
            add_matrices()
        elif choice == "2":
            multiply_matrix_by_constant()
        elif choice == "3":
            multiply_matrices()
        elif choice == "4":
            transpose_matrix()
        elif choice == "5":
            calculate_determinant()
        elif choice == "6":
            inverse_matrix()
        elif choice == "0":
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()

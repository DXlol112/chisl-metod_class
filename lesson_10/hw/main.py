import numpy as np


def print_augmented(A, b, title=""):
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "  ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")


def gauss_solve(A, b, pivoting=True, eps=1e-12):
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)
    swaps = 0

    print_augmented(A, b, "Исходная расширенная матрица [A | b]")

    # Прямой ход
    for k in range(n):
        pivot = k
        if pivoting:
            pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[pivot][k]) < eps:
            raise ValueError("Ведущий элемент близок к нулю")

        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1
            print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
            print_augmented(A, b)

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
            print_augmented(A, b)

    # Обратная подстановка
    x = [0.0] * n
    print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")

    return x, swaps


def task1():
    A = [
        [2, 4, -2],
        [1, 3, 1],
        [3, 5, -3],
    ]
    b = [2, 7, 1]

    print("Задача 1. Система с перестановкой строк")
    print_augmented(A, b, "1. Расширенная матрица [A | b]")
    print("\n2. Проверка вырожденности")
    print(f"det(A) = {np.linalg.det(A):.6g}")
    rank = np.linalg.matrix_rank(A)
    print(f"rank(A) = {rank}")
    print(f"cond(A) = {np.linalg.cond(A):.6g}")
    print("Матрица невырождена:", rank == len(A))

    print("\n3. Метод Гаусса без pivoting")
    x_without, swaps_without = gauss_solve(A, b, pivoting=False)

    print("\n4. Метод Гаусса с pivoting")
    x_with, swaps_with = gauss_solve(A, b)

    x_numpy = np.linalg.solve(A, b)
    print("\n5. Сравнение решений")
    print("NumPy:", x_numpy)
    print("Оба варианта совпадают:", np.allclose(x_without, x_with))
    print("Вариант      | Решение          | Совпадает с NumPy | Перестановок строк")
    for name, x, swaps in [
        ("Без pivoting", x_without, swaps_without),
        ("С pivoting", x_with, swaps_with),
    ]:
        solution = str([round(v, 6) for v in x])
        print(f"{name:12} | {solution:16} | {str(np.allclose(x, x_numpy)):17} | {swaps}")

    print("\n6. Проверка подстановкой")
    for name, x in [("Без pivoting", x_without), ("С pivoting", x_with)]:
        left = np.array(A) @ x
        print(f"{name}: Ax = {left}, b = {b}, совпадает: {np.allclose(left, b)}")


def task2():
    A = [
        [10, 2, 1],
        [1, 8, 2],
        [2, 1, 12],
    ]
    B = [
        [1, 2, 10],
        [2, 8, 1],
        [12, 1, 2],
    ]
    b = [13, 11, 15]
    results = []

    print("\nЗадача 2. Диагональное преобладание и его потеря")
    for name, matrix in [("A", A), ("B", B)]:
        print(f"\nСистема {name}")
        print("Проверка диагонального преобладания по строкам:")
        dominance = True
        for i in range(len(matrix)):
            diagonal = abs(matrix[i][i])
            others = sum(abs(matrix[i][j]) for j in range(len(matrix)) if j != i)
            print(f"Строка {i+1}: {diagonal} > {others}: {diagonal > others}")
            if diagonal <= others:
                dominance = False

        det = np.linalg.det(matrix)
        cond = np.linalg.cond(matrix)
        print(f"det(A) = {det:.6g}")
        print(f"rank(A) = {np.linalg.matrix_rank(matrix)}")
        print(f"cond(A) = {cond:.6g}")

        print("\nМетод Гаусса без pivoting")
        x_without, _ = gauss_solve(matrix, b, pivoting=False)
        print("\nМетод Гаусса с pivoting")
        x_with, _ = gauss_solve(matrix, b)

        x_numpy = np.linalg.solve(matrix, b)
        error_without = np.max(np.abs(np.array(x_without) - x_numpy))
        error_with = np.max(np.abs(np.array(x_with) - x_numpy))
        print("\nNumPy:", x_numpy)
        print("Без pivoting:", x_without)
        print("С pivoting:", x_with)
        print("Максимальная абсолютная ошибка без pivoting:", error_without)
        print("Максимальная абсолютная ошибка с pivoting:", error_with)
        results.append((name, dominance, det, cond, error_without, error_with))

    print("\nСистема | Диагональное преобладание | det A | cond(A)  | Ошибка без pivoting | Ошибка с pivoting")
    for name, dominance, det, cond, error_without, error_with in results:
        print(f"{name:7} | {str(dominance):25} | {det:5.0f} | {cond:8.6f} | {error_without:19.3e} | {error_with:.3e}")


if __name__ == "__main__":
    task1()
    task2()

import numpy as np


def print_augmented(A, b, title=""):
    """Печатает расширенную матрицу [A | b]."""
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = "  ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")


def gauss_solve(A, b, verbose=True, eps=1e-12):
    """
    Решает СЛАУ Ax = b методом Гаусса с частичным выбором ведущего элемента.
    Возвращает вектор решения x.
    """
    A = [row[:] for row in A]   # копия, чтобы не портить исходную матрицу
    b = b[:]
    n = len(A)

    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b]")

    # ── Прямой ход ──────────────────────────────────────────
    for k in range(n):
        # 1. Выбор ведущего элемента: ищем максимум по модулю в столбце k
        pivot = max(range(k, n), key=lambda i: abs(A[i][k]))
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")

        # 2. При необходимости меняем строки
        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            if verbose:
                print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                print_augmented(A, b)

        # 3. Исключаем элементы под диагональю в столбце k
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} − ({factor:.4f}) · R{k+1}")
                print_augmented(A, b)

    # ── Обратный ход ────────────────────────────────────────
    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")

    return x




def gauss_solve_without_pivot(A, b, eps=1e-12):
    """Решает СЛАУ методом Гаусса без перестановки строк."""
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)

    print_augmented(A, b, "Исходная расширенная матрица [A | b]")

    for k in range(n):
        if abs(A[k][k]) < eps:
            raise ValueError("Ведущий элемент близок к нулю")

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            print(f"\nШаг {k + 1}: R{i + 1} = R{i + 1} − ({factor:.4f}) · R{k + 1}")
            print_augmented(A, b)

    x = [0.0] * n
    print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        print(f"x{i + 1} = ({b[i]:.4f} − {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")

    return x

def task1():
    A = [
        [1, 2, 3, 4],
        [2, 3, 4, 1],
        [3, 4, 1, 2],
        [4, 1, 2, 3],
    ]
    b = [30, 25, 24, 27]
    A_np = np.array(A, dtype=float)
    b_np = np.array(b, dtype=float)

    print("Задача 1. Система 4×4")
    print_augmented(A, b, "1. Расширенная матрица [A | b]")

    print("\n2. Проверка матрицы на вырожденность")
    print(f"det(A)  = {np.linalg.det(A_np):.6g}")
    print(f"rank(A) = {np.linalg.matrix_rank(A_np)}")
    print(f"cond(A) = {np.linalg.cond(A_np):.6g}")

    print("\n3. Метод Гаусса без выбора ведущего элемента")
    x_without_pivot = gauss_solve_without_pivot(A, b)

    print("\n4. Метод Гаусса с выбором ведущего элемента")
    x_with_pivot = gauss_solve(A, b)

    print("\n5. Сравнение решений с NumPy")
    x_numpy = np.linalg.solve(A_np, b_np)
    print("Решение NumPy:", x_numpy)
    print("Оба варианта совпадают:", "да" if np.allclose(x_without_pivot, x_with_pivot) else "нет")

    print("\n6. Проверка подстановкой в исходные уравнения")
    methods = ("Без выбора ведущего элемента", "С выбором ведущего элемента")
    for method, x in zip(methods, (x_without_pivot, x_with_pivot)):
        left_sides = A_np @ x
        matches = "да" if np.allclose(left_sides, b_np) else "нет"
        print(f"{method} | Ax = {left_sides} | совпадает с b — {matches}")


def main():
    task1()
    
if __name__ == "__main__":
    main()

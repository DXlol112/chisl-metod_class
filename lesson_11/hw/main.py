from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


ASSETS = Path(__file__).resolve().parents[2] / "assets" / "lesson_11"


def jacobi(A, b, eps=1e-10, max_iter=1000, x0=None):
    x = np.zeros(len(b)) if x0 is None else np.array(x0, dtype=float)
    diag = np.diag(A)
    if np.any(diag == 0):
        raise ValueError("На диагонали есть нули")

    journal = []
    initial_residual = np.linalg.norm(A @ x - b)

    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)

        journal.append({"iter": k, "residual": residual, "step": step})

        if residual < eps:
            return x_new, journal, "ok"
        if residual > 1e6 * max(1, initial_residual):
            return x_new, journal, "diverged"

        x = x_new

    return x, journal, "max_iter"


def check_dominance(A):
    print("Строка | |a_ii| | Сумма остальных | Строгое преобладание")
    for i in range(len(A)):
        diag = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - diag
        print(f"{i + 1:6} | {diag:6.0f} | {off:13.0f} | {'Да' if diag > off else 'Нет'}")


def spectral_radius(A):
    D_inv = np.diag(1 / np.diag(A))
    B = np.eye(len(A)) - D_inv @ A
    return np.max(np.abs(np.linalg.eigvals(B)))


def task1():
    results = []
    for n in [20, 50]:
        h = 1 / (n + 1)
        A = (np.diag(np.full(n, 2))
             + np.diag(np.full(n - 1, -1), 1)
             + np.diag(np.full(n - 1, -1), -1)) / h**2
        b = np.ones(n)
        nodes = np.arange(1, n + 1) * h
        u_exact = nodes * (1 - nodes) / 2

        print(f"\nn = {n}, h = {h:.6f}")
        check_dominance(A)
        print(f"Спектральный радиус: {spectral_radius(A):.6f}")

        u, journal, status = jacobi(A, b, eps=1e-8, max_iter=20000)
        error = np.max(np.abs(u - u_exact))
        print(f"Статус: {status}")
        print(f"Итераций: {len(journal)}")
        print(f"Невязка: {journal[-1]['residual']:.3e}")
        print(f"Максимальная ошибка: {error:.3e}")
        results.append((n, len(journal), error))

        iters = [r["iter"] for r in journal]
        residuals = [r["residual"] for r in journal]
        steps = [r["step"] for r in journal]

        fig, axes = plt.subplots(1, 2, figsize=(12, 4))
        axes[0].plot(nodes, u_exact, label="Точное решение")
        axes[0].plot(nodes, u, "o", markersize=3, label="Якоби")
        axes[0].set_xlabel("x")
        axes[0].set_ylabel("u(x)")
        axes[0].set_title(f"Решение, n = {n}")

        axes[1].semilogy(iters, residuals, label="Невязка")
        axes[1].semilogy(iters, steps, label="Шаг")
        axes[1].set_xlabel("Итерация")
        axes[1].set_title(f"Сходимость, n = {n}")

        for ax in axes:
            ax.grid(True, alpha=0.3)
            ax.legend()
        fig.tight_layout()
        fig.savefig(ASSETS / f"task-1-n{n}.png", dpi=150)

    print("\nn  | Итераций | Максимальная ошибка")
    for n, iterations, error in results:
        print(f"{n:2} | {iterations:8} | {error:.3e}")


def task2():
    A = np.array([[1, 2, -3, 1],
                  [4, -1, 1, 2],
                  [2, 3, 1, -1],
                  [1, -2, 3, 5]], dtype=float)
    b = np.array([5, 0, 10, 3], dtype=float)
    order = [1, 0, 3, 2]
    other_order = [1, 2, 0, 3]

    # Переставляем строки матрицы и соответствующие элементы b.
    systems = [("Исходная", A, b),
               ("Строки 2, 1, 4, 3", A[order], b[order]),
               ("Строки 2, 3, 1, 4", A[other_order], b[other_order])]
    starts = [("Нули", np.zeros(4)),
              ("Единицы", np.ones(4)),
              ("Случайный", np.random.default_rng(0).normal(size=4))]

    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    for name, matrix, vector in systems:
        print(f"\n{name}")
        check_dominance(matrix)
        print(f"Спектральный радиус: {spectral_radius(matrix):.6f}")

        print("Начальное приближение | Итераций | Статус   | Невязка")
        for start_name, x0 in starts:
            x, journal, status = jacobi(matrix, vector, 1e-10, 500, x0)
            print(f"{start_name:21} | {len(journal):8} | {status:8} | "
                  f"{journal[-1]['residual']:.3e}")

            if status == "ok":
                print(f"Решение: {np.round(x, 8)}")

            if start_name == "Нули":
                iters = [r["iter"] for r in journal]
                axes[0].semilogy(iters, [r["residual"] for r in journal], label=name)
                axes[1].semilogy(iters, [r["step"] for r in journal], label=name)

    axes[0].set_title("Невязка")
    axes[1].set_title("Шаг")
    for ax in axes:
        ax.set_xlabel("Итерация")
        ax.grid(True, alpha=0.3)
        ax.legend()
    fig.tight_layout()
    fig.savefig(ASSETS / "task-2-convergence.png", dpi=150)


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    print("Задача 1")
    task1()
    print("\nЗадача 2")
    task2()
    plt.show()


if __name__ == "__main__":
    main()

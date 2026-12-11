import numpy as np
import matplotlib.pyplot as plt

# ── Данные: таблица значений sin(x) ────────────────────────
x_table = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y_table = np.sin(x_table)

print("Таблица:")
print("x:", x_table)
print("y:", np.round(y_table, 4))

# ── Линейная интерполяция ──────────────────────────────────
def linear_interp(x_nodes, y_nodes, x):
    """
    Кусочно-линейная интерполяция.
    Ищет отрезок [x_i, x_{i+1}], содержащий x, и вычисляет y на прямой.
    """
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")

# ── Полином Лагранжа ───────────────────────────────────────
def lagrange(x_nodes, y_nodes, x):
    """
    Интерполяционный полином Лагранжа.
    Суммирует y_i * L_i(x), где L_i(x) = prod_{j != i} (x - x_j)/(x_i - x_j).
    """
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result

# ── Восстановление промежуточных значений ──────────────────
x_test = np.array([0.25, 0.75, 1.25, 1.75, 2.25, 2.75])

print("\nВосстановленные значения:")
print(f"{'x':>6} | {'sin(x)':>10} | {'линейно':>10} | {'Лагранж':>10} | "
      f"{'ошибка лин':>12} | {'ошибка Лагр':>12}")
print("-" * 75)

for x in x_test:
    true_val = np.sin(x)         # «эталон»
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    err_lin = abs(lin - true_val)
    err_lag = abs(lag - true_val)
    print(f"{x:>6.2f} | {true_val:>10.6f} | {lin:>10.6f} | {lag:>10.6f} | "
          f"{err_lin:>12.2e} | {err_lag:>12.2e}")

# ── Визуализация ───────────────────────────────────────────
x_dense = np.linspace(x_table[0], x_table[-1], 300)
y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(10, 6))
plt.plot(x_dense, np.sin(x_dense), 'k--', lw=1, label='sin(x) — истина')
plt.plot(x_dense, y_linear, 'b-', lw=2, label='линейная интерполяция')
plt.plot(x_dense, y_lagrange, 'r-', lw=1.5, label='полином Лагранжа')
plt.plot(x_table, y_table, 'ko', markersize=8, label='узлы таблицы')
plt.axhline(0, color='gray', lw=0.5)
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Интерполяция табличных данных')
plt.xlabel('x')
plt.ylabel('y')
plt.tight_layout()


def task1():
    x_nodes = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
    y_nodes = np.array([1.0, 2.718, 7.389, 20.086, 54.598])
    x_points = np.array([0.5, 1.5, 2.5, 3.5])

    print("Task № 1 (функция e^x)")

    print(f"{'x':>6} | {'e^x (эталон)':>12} | {'Линейная':>10} | {'Ошибка':>10} | "
          f"{'Лагранж':>10} | {'Ошибка':>10}")
    print("-" * 75)

    for x in x_points:
        true_val = np.exp(x)
        lin = linear_interp(x_nodes, y_nodes, x)
        lag = lagrange(x_nodes, y_nodes, x)
        err_lin = abs(lin - true_val)
        err_lag = abs(lag - true_val)
        print(f"{x:>6.1f} | {true_val:>12.6f} | {lin:>10.6f} | {err_lin:>10.6f} | "
              f"{lag:>10.6f} | {err_lag:>10.6f}")

    x_grid = np.linspace(x_nodes[0], x_nodes[-1], 300)
    y_lin_grid = np.array([linear_interp(x_nodes, y_nodes, x) for x in x_grid])
    y_lag_grid = np.array([lagrange(x_nodes, y_nodes, x) for x in x_grid])

    plt.figure(figsize=(10, 6))
    plt.plot(x_grid, np.exp(x_grid), 'k--', lw=1.5, label='$e^x$ — истина')
    plt.plot(x_grid, y_lin_grid, 'b-', lw=2, label='линейная интерполяция')
    plt.plot(x_grid, y_lag_grid, 'r-', lw=1.5, label='полином Лагранжа')
    plt.plot(x_nodes, y_nodes, 'ko', markersize=8, label='узлы таблицы')
    plt.axhline(0, color='gray', lw=0.5)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.title('Задача 1: Интерполяция функции $f(x) = e^x$')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.tight_layout()

def task2():
    f = lambda x: 1.0 / (1.0 + 25.0 * x**2)
    n_values = [4, 8, 12, 16]
    colors = ['tab:blue', 'tab:green', 'tab:orange', 'tab:red']
    x_grid = np.linspace(-1.0, 1.0, 500)
    y_true = f(x_grid)

    print("Task № 2 (Феномен Рунге)")
    print(f"{'n':>4} | {'Узлов':>6} | {'Максимальная ошибка':>22}")
    print("-" * 55)

    plt.figure(figsize=(10, 6))
    plt.plot(x_grid, y_true, 'k--', lw=2, label='истинная $f(x)$', zorder=5)

    for n, color in zip(n_values, colors):
        x_nodes = np.linspace(-1.0, 1.0, n + 1)
        y_nodes = f(x_nodes)

        y_lag = np.array([lagrange(x_nodes, y_nodes, x) for x in x_grid])
        max_err = np.max(np.abs(y_lag - y_true))

        print(f"{n:>4} | {n + 1:>6} | {max_err:>22.6f}")

        plt.plot(x_grid, y_lag, color=color, lw=1.5,
                 label=f'Лагранж ($n={n}$), err={max_err:.2f}')
        plt.plot(x_nodes, y_nodes, 'o', color=color, markersize=4)

    plt.ylim(-1.0, 2.0)
    plt.axhline(0, color='gray', lw=0.5)
    plt.grid(True, alpha=0.3)
    plt.legend(loc='upper right')
    plt.title('Задача 2: Феномен Рунге для $f(x) = \\frac{1}{1 + 25x^2}$')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.tight_layout()


def main():
    print("\n" * 2)
    task1()

    print("\n" * 3)
    task2()


    plt.show()

if __name__ == "__main__":
    main()

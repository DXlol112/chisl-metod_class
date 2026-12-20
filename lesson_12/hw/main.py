import numpy as np
import matplotlib.pyplot as plt


def linear_interp(x_nodes, y_nodes, x):
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона")


def lagrange(x_nodes, y_nodes, x):
    result = 0.0
    for i in range(len(x_nodes)):
        L_i = 1.0
        for j in range(len(x_nodes)):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result


def task1():
    x_nodes = np.arange(0, 3.5, 0.5)
    y_nodes = [1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086]
    x_points = [0.25, 0.75, 1.25, 1.75, 2.25, 2.75]
    errors_lin = []
    errors_lag = []

    print(f"{'x':>6} | {'e^x (эталон)':>13} | {'Линейная':>10} | {'Ошибка лин.':>11} | "
          f"{'Лагранж':>10} | {'Ошибка Лагр.':>12}")
    for x in x_points:
        true_val = np.exp(x)
        lin = linear_interp(x_nodes, y_nodes, x)
        lag = lagrange(x_nodes, y_nodes, x)
        err_lin = abs(lin - true_val)
        err_lag = abs(lag - true_val)
        errors_lin.append(err_lin)
        errors_lag.append(err_lag)
        print(f"{x:6.2f} | {true_val:13.6f} | {lin:10.6f} | {err_lin:11.6f} | "
              f"{lag:10.6f} | {err_lag:12.6f}")

    print(f"Отношение максимальных ошибок: {max(errors_lin) / max(errors_lag):.2f}")
    h = 0.5
    bound = np.exp(3) * h**2 / 8 + 0.0005
    print(f"Оценка ошибки линейной интерполяции: {bound:.6f}")

    x_grid = np.linspace(0, 3, 301)
    plt.figure()
    plt.plot(x_grid, np.exp(x_grid), 'k--', label='Истинная $e^x$')
    plt.plot(x_grid, [linear_interp(x_nodes, y_nodes, x) for x in x_grid],
             label='Линейная интерполяция')
    plt.plot(x_grid, [lagrange(x_nodes, y_nodes, x) for x in x_grid],
             ':', label='Полином Лагранжа')
    plt.scatter(x_nodes, y_nodes, color='black', label='Узлы', zorder=5)
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Задача 1. Интерполяция экспоненты')
    plt.grid()
    plt.legend()
    plt.tight_layout()


def task2():
    x_nodes = np.linspace(-2, 2, 9)
    y_nodes = np.abs(x_nodes)
    x_points = [-1.75, -0.75, -0.25, 0.25, 0.75, 1.75]

    print("x:", x_nodes)
    print("y:", y_nodes)
    print(f"{'x':>6} | {'|x| (эталон)':>13} | {'Линейная':>10} | {'Ошибка лин.':>11} | "
          f"{'Лагранж':>10} | {'Ошибка Лагр.':>12}")
    for x in x_points:
        true_val = abs(x)
        lin = linear_interp(x_nodes, y_nodes, x)
        lag = lagrange(x_nodes, y_nodes, x)
        print(f"{x:6.2f} | {true_val:13.6f} | {lin:10.6f} | {abs(lin - true_val):11.6f} | "
              f"{lag:10.6f} | {abs(lag - true_val):12.6f}")

    x_grid = np.linspace(-2, 2, 401)
    plt.figure()
    plt.plot(x_grid, np.abs(x_grid), 'k-', label='Истинная $|x|$')
    plt.plot(x_grid, [linear_interp(x_nodes, y_nodes, x) for x in x_grid],
             '--', label='Линейная интерполяция')
    plt.plot(x_grid, [lagrange(x_nodes, y_nodes, x) for x in x_grid],
             label='Полином Лагранжа')
    plt.scatter(x_nodes, y_nodes, color='black', label='Узлы', zorder=5)
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Задача 2. Интерполяция функции $|x|$')
    plt.grid()
    plt.legend()
    plt.tight_layout()


def task3():
    x_nodes = np.arange(0, 24, 2)
    y_nodes = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5,
                        23.1, 24.0, 23.2, 20.1, 17.5, 15.8])
    true_val = 23.1
    y_nodes = y_nodes[x_nodes != 12]
    x_nodes = x_nodes[x_nodes != 12]

    lin = linear_interp(x_nodes, y_nodes, 12)
    lag = lagrange(x_nodes, y_nodes, 12)
    print(f"{'Метод':>10} | {'Значение':>10} | {'Абс. ошибка':>12} | {'Отн. ошибка, %':>15}")
    for method, value in [('Линейная', lin), ('Лагранж', lag)]:
        error = abs(value - true_val)
        relative = error / abs(true_val) * 100
        # Округление положительной температуры до десятых.
        rounded = np.floor(value * 10 + 0.5) / 10
        print(f"{method:>10} | {rounded:10.1f} | {error:12.3f} | {relative:15.2f}")

    print(f"\n{'Час':>4} | {'Линейная':>10} | {'Лагранж':>10} | {'Разница':>10}")
    for x in [3, 7, 13, 19]:
        a = linear_interp(x_nodes, y_nodes, x)
        b = lagrange(x_nodes, y_nodes, x)
        print(f"{x:4} | {a:10.3f} | {b:10.3f} | {abs(a - b):10.3f}")

    x_grid = np.linspace(0, 22, 441)
    plt.figure(figsize=(9, 5))
    plt.plot(x_grid, [linear_interp(x_nodes, y_nodes, x) for x in x_grid],
             label='Линейная интерполяция')
    plt.plot(x_grid, [lagrange(x_nodes, y_nodes, x) for x in x_grid],
             label='Полином Лагранжа')
    plt.scatter(x_nodes, y_nodes, color='black', label='Узлы', zorder=5)
    plt.scatter(12, lin, color='tab:blue', marker='s', label='Линейная в 12:00', zorder=6)
    plt.scatter(12, lag, facecolors='none', edgecolors='tab:orange',
                s=180, linewidths=2, label='Лагранж в 12:00', zorder=7)
    plt.scatter(12, true_val, color='red', marker='*', s=80, label='Истинная точка', zorder=8)
    plt.xlabel('Час')
    plt.ylabel('Температура, °C')
    plt.title('Задача 3. Восстановление температуры')
    plt.grid()
    plt.legend()
    plt.tight_layout()


def main():
    print("Задача 1")
    task1()

    print("\nЗадача 2")
    task2()

    print("\nЗадача 3")
    task3()

    plt.show()


if __name__ == "__main__":
    main()

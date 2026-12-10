# Практика № 12

Полный код [main.py](./main.py)

## Задание 1

```python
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
```

Вывод программы:

```text
Task № 1 (функция e^x)
     x | e^x (эталон) |   Линейная |     Ошибка |    Лагранж |     Ошибка
---------------------------------------------------------------------------
   0.5 |     1.648721 |   1.859000 |   0.210279 |   1.466469 |   0.182253
   1.5 |     4.481689 |   5.053500 |   0.571811 |   4.571594 |   0.089905
   2.5 |    12.182494 |  13.737500 |   1.555006 |  12.076719 |   0.105775
   3.5 |    33.115452 |  37.342000 |   4.226548 |  33.412844 |   0.297392
```

![task1_plot](./assets/task1_plot.png)

Вывод: Лагранж намного точнее линейной интерполяции, потому что строит плавную кривую сразу через все точки, а не соединяет их прямыми отрезками. В середине таблицы разница в точности становится огромной. По линейной интерполяции видно: чем круче загибается график функции, тем сильнее промахивается прямая линия.

## Задание 2

```python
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
```

Вывод программы:

```text
Task № 2 (Феномен Рунге)
   n |  Узлов |    Максимальная ошибка
-------------------------------------------------------
   4 |      5 |               0.438351
   8 |      9 |               1.045166
  12 |     13 |               3.662868
  16 |     17 |              14.387237
```

![task2_plot](./assets/task2_plot.png)

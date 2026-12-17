import matplotlib.pyplot as plt
import numpy as np
import math

def bisection(f, a, b, eps=1e-6, max_iter=100):
    history = []
    for k in range(1, max_iter + 1):
        c = (a + b) / 2.0
        fc = f(c)
        width = b - a
        history.append((k, a, b, c, fc, width))

        if width < eps or fc == 0:
            return c, history

        if f(a) * fc < 0:
            b = c
        else:
            a = c

    return (a + b) / 2.0, history

def task1():
    f =  lambda x: x**3 - 2 * x - 5
    a, b = 2.0, 3.0
    eps = 1e-6

    # 1. Проверка смены знака
    print(f"1. Проверка знаков: f({a}) = {f(a)}, f({b}) = {f(b)}")

    # 2 и 3. Поиск корня и вывод журнала итераций
    root, history = bisection(f, a, b, eps=eps)

    print("\n3. Журнал итераций:")
    print(f"{'k':>2} | {'a':>10} | {'b':>10} | {'c':>10} | {'f(c)':>13} | {'b-a':>13}")
    print("-" * 72)
    for k, curr_a, curr_b, c, fc, width in history:
        print(f"{k:2d} | {curr_a:10.6f} | {curr_b:10.6f} | {c:10.6f} | {fc:13.6e} | {width:13.6e}")

    # 4. Проверка результата
    residual = abs(f(root))
    print("\n")
    print(f"\nНайденный корень: {root}")
    print(f"4. Проверка |f(c)| < {eps}: |f({root})| = {residual:.2e} -> {residual < eps}")

def task2():
    f = lambda x: x**3 - 4 * x
    eps = 1e-8

    xs = np.arange(-3.0, 3.5, 0.5)

    x_plot = np.linspace(-3, 3, 300)
    plt.figure(figsize=(7, 4))
    plt.plot(x_plot, f(x_plot), label="f(x) = x^3 - 4x")
    plt.axhline(0, color="black", linewidth=1)
    plt.scatter([-2, 0, 2], [0, 0, 0], color="red", zorder=5, label="Корни")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.title("График f(x) = x^3 - 4x на [-3, 3]")

    print("\n2. Проверка знаков в целых точках:")
    for pt in [-3, -2, -1, 0, 1, 2, 3]:
        print(f"f({pt:2d}) = {f(pt):3d}")

    intervals = [(-3.0, -1.0), (-1.0, 1.0), (1.0, 3.0)]
    exact_roots = [-2.0, 0.0, 2.0]

    print("\n5. Сравнительная таблица:")
    print(f"{'интервал':<14} | {'корень (числ.)':>14} | {'корень (аналит.)':>16} | {'|Δ|':>10} | {'итераций':>8}")
    print("-" * 74)

    for (a, b), exact in zip(intervals, exact_roots):
        root, hist = bisection(f, a, b, eps=eps)
        delta = abs(root - exact)
        iters = len(hist)
        interval_str = f"[{a:.0f}, {b:.0f}]"
        print(f"{interval_str:<14} | {root:14.8f} | {exact:16.8f} | {delta:10.2e} | {iters:8d}")


def task3():
    f = lambda x: math.exp(x) - 3 * x
    a, b = 0.0, 1.0
    delta_0  = b - a

    print(f"1. Проверка знаков: f(0) = {f(0):.4f} > 0, f(1) = {f(1):.4f} < 0")

    eps_list = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
    iterations_list = []
    theory_iterations = []

    print("\n3 и 5. Таблица результатов и сравнение с теорией:")
    print(f"{'eps':<8} | {'итер. (k)':>9} | {'делений (n)':>11} | {'теор. ceil':>10} | {'финал. длина':>13} | {'|f(корень)|':>13}")
    print("-" * 78)

    for eps in eps_list:
        root, hist = bisection(f, a, b, eps=eps)
        k_iters = len(hist)
        n_divs = k_iters - 1
        final_width = hist[-1][5]
        f_val = abs(f(root))
        log_divisions = math.log2(delta_0 / eps)
        n_theory = math.ceil(log_divisions)

        iterations_list.append(k_iters)
        theory_iterations.append(log_divisions + 1)

        print(f"{eps:<8.0e} | {k_iters:9d} | {n_divs:11d} | {n_theory:10d} | {final_width:13.6e} | {f_val:13.6e}")

    plt.figure(figsize=(7, 4.5))
    plt.semilogx(eps_list, iterations_list, "o-", label="Фактическое число итераций")
    plt.semilogx(eps_list, theory_iterations, "s--", label=r"Теория: $1 + \log_2(\Delta_0 / \varepsilon)$")
    plt.gca().invert_xaxis()  # уменьшение eps слева направо
    plt.xlabel(r"Точность $\varepsilon$ (лог-шкала)")
    plt.ylabel("Число итераций")
    plt.title("Зависимость числа итераций от точности (метод бисекции)")
    plt.grid(True, which="both", linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()


def main():
    print("\nЗадание № 1")
    task1()

    print("\nЗадание № 2")
    task2()

    print("\nЗадание № 3")
    task3()

    plt.show()

if __name__ == "__main__":
    main()
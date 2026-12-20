import math
import matplotlib.pyplot as plt


def newton(f, df, x0, eps=1e-10, max_iter=100):
    journal = []
    x = x0

    for k in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            return x, journal, "zero_derivative"

        x_new = x - fx / dfx
        step = abs(x_new - x)
        journal.append((k, x, fx, dfx, x_new, step))

        if step < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new

    return x, journal, "max_iter"


def secant(f, x0, x1, eps=1e-10, max_iter=100):
    journal = []

    for k in range(1, max_iter + 1):
        f0, f1 = f(x0), f(x1)
        if f1 - f0 == 0:
            return x1, journal, "zero_denominator"

        x_new = x1 - f1 * (x1 - x0) / (f1 - f0)
        step = abs(x_new - x1)
        journal.append((k, x0, x1, f1, x_new, step))

        if step < eps or abs(f1) < eps:
            return x_new, journal, "ok"
        x0, x1 = x1, x_new

    return x1, journal, "max_iter"


def bisection(f, a, b, eps=1e-10, max_iter=200):
    journal = []
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")

    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        journal.append((k, a, b, c, fc, b - a))

        if fc == 0 or b - a < eps:
            return c, journal

        if fa * fc < 0:
            b = c
        else:
            a = c
            fa = fc

    return c, journal


def print_journal(title, columns, journal):
    print(f"\n{title}")
    print(f"{'k':>3} | " + " | ".join(f"{name:>15}" for name in columns))
    for k, *values in journal:
        print(f"{k:3} | " + " | ".join(f"{value:15.10g}" for value in values))


def task1():
    f = lambda x: x**3 - 2*x - 5
    df = lambda x: 3*x**2 - 2

    print(f"f(2) = {f(2)}, f(3) = {f(3)}")

    root_b, jb = bisection(f, 2, 3)
    root_n, jn, _ = newton(f, df, 2)
    root_s, js, _ = secant(f, 2, 3)

    print_journal("Бисекция", ("a", "b", "c", "f(c)", "b-a"), jb)
    print_journal("Ньютон", ("x", "f(x)", "f'(x)", "x_new", "шаг"), jn)
    print_journal("Секущие", ("x_prev", "x_curr", "f_curr", "x_new", "шаг"), js)

    print("\nМетод    | Корень         | Итераций")
    print(f"Бисекция | {root_b:.12f} | {len(jb)}")
    print(f"Секущие  | {root_s:.12f} | {len(js)}")
    print(f"Ньютон   | {root_n:.12f} | {len(jn)}")


def task2():
    f = lambda x: x**3 - 2*x + 2
    df = lambda x: 3*x**2 - 2

    x_ext = math.sqrt(2 / 3)
    print(f"Значения в экстремумах: {f(-x_ext):.6f}, {f(x_ext):.6f}")

    root_bad, j_bad, status = newton(f, df, 0)
    root_n, jn, _ = newton(f, df, -2)
    root_s, js, _ = secant(f, -2, -1)
    root_b, jb = bisection(f, -2, -1)

    print_journal("Ньютон, x0 = 0", ("x", "f(x)", "f'(x)", "x_new", "шаг"), j_bad)
    print_journal("Ньютон, x0 = -2", ("x", "f(x)", "f'(x)", "x_new", "шаг"), jn)
    print_journal("Секущие", ("x_prev", "x_curr", "f_curr", "x_new", "шаг"), js)
    print_journal("Бисекция", ("a", "b", "c", "f(c)", "b-a"), jb)

    print("\nМетод    | Старт   | Корень         | Итераций")
    bad_result = f"{root_bad:.12f}" if status == "ok" else "нет сходимости"
    print(f"Ньютон   | 0       | {bad_result:>14} | {len(j_bad)}")
    print(f"Ньютон   | -2      | {root_n:.12f} | {len(jn)}")
    print(f"Секущие  | -2, -1  | {root_s:.12f} | {len(js)}")
    print(f"Бисекция | [-2,-1] | {root_b:.12f} | {len(jb)}")

    xs = [i / 100 for i in range(-300, 301)]
    plt.figure()
    plt.plot(xs, [f(x) for x in xs], label="f(x) = x³ - 2x + 2")
    plt.axhline(0, color="black")
    plt.scatter([root_b], [0], color="red", label=f"Корень: {root_b:.6f}")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.xlim(-3, 3)
    plt.grid()
    plt.legend()
    plt.title("Задача 2")


def task3():
    f = lambda x: math.cos(x) - 0.5*x
    df = lambda x: -math.sin(x) - 0.5

    print(f"f(0) = {f(0):.6f}, f(2) = {f(2):.6f}")

    root_b, jb = bisection(f, 0, 2)
    root_n, jn, _ = newton(f, df, 0)
    root_s, js, _ = secant(f, 0, 2)

    print_journal("Бисекция", ("a", "b", "c", "f(c)", "b-a"), jb)
    print_journal("Ньютон, k = 0.5", ("x", "f(x)", "f'(x)", "x_new", "шаг"), jn)
    print_journal("Секущие", ("x_prev", "x_curr", "f_curr", "x_new", "шаг"), js)

    print("\nМетод    | Корень         | Итераций")
    print(f"Бисекция | {root_b:.12f} | {len(jb)}")
    print(f"Секущие  | {root_s:.12f} | {len(js)}")
    print(f"Ньютон   | {root_n:.12f} | {len(jn)}")

    results = [(0.5, root_n, len(jn))]
    for k in [1, 2, 5]:
        f = lambda x: math.cos(x) - k*x
        df = lambda x: -math.sin(x) - k
        root, journal, _ = newton(f, df, 0)
        print_journal(f"Ньютон, k = {k}", ("x", "f(x)", "f'(x)", "x_new", "шаг"), journal)
        results.append((k, root, len(journal)))

    print("\nk   | Корень         | Итераций Ньютона")
    for k, root, iterations in results:
        print(f"{k:<3} | {root:.12f} | {iterations}")

    f = lambda x: math.cos(x) - 0.5*x
    df = lambda x: -math.sin(x) - 0.5
    reference, _ = bisection(f, 0, 2, eps=1e-15)

    results = []
    for eps in [1e-4, 1e-8, 1e-12]:
        root, journal, _ = newton(f, df, 0, eps)
        print_journal(f"Ньютон, eps = {eps:.0e}", ("x", "f(x)", "f'(x)", "x_new", "шаг"), journal)
        results.append((eps, len(journal), abs(root - reference)))

    print(f"\nЭталонный корень (бисекция, eps = 1e-15): {reference:.15f}")
    print("eps   | Итераций | Фактическая ошибка")
    for eps, iterations, error in results:
        print(f"{eps:.0e} | {iterations:8} | {error:.3e}")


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

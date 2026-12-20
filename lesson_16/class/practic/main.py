import numpy as np
import matplotlib.pyplot as plt

# ── 1. Таблица скорости ────────────────────────────────────
t = np.arange(0.0, 5.01, 0.5)      # 0, 0.5, ..., 5.0
h = t[1] - t[0]
v = 2 * t + 1                       # скорость (м/с)

S_true = 30.0                       # точный путь

print("Таблица скорости:")
print("t:", t)
print("v:", v)


# ── 2. Методы интегрирования ───────────────────────────────
def rect_left(y, h):
    """Левые прямоугольники: h * sum(y[:-1])."""
    return h * np.sum(y[:-1])


def rect_right(y, h):
    """Правые прямоугольники: h * sum(y[1:])."""
    return h * np.sum(y[1:])


def rect_middle(y, h):
    """
    Средние прямоугольники.
    Для табличных данных без истинной функции приближаем f(x_i + h/2) как (y[i]+y[i+1])/2.
    Это эквивалентно трапециям — упрощённый вариант.
    """
    mids = 0.5 * (y[:-1] + y[1:])
    return h * np.sum(mids)


def trapezoid(y, h):
    """Метод трапеций."""
    return h * (0.5 * y[0] + np.sum(y[1:-1]) + 0.5 * y[-1])


S_left  = rect_left(v, h)
S_right = rect_right(v, h)
S_mid   = rect_middle(v, h)
S_trap  = trapezoid(v, h)

print("\nПройденный путь (точный: 30.0):")
print(f"левые прямоугольники:  {S_left:.4f}   ошибка = {abs(S_left - S_true):.4f}")
print(f"правые прямоугольники: {S_right:.4f}   ошибка = {abs(S_right - S_true):.4f}")
print(f"средние прямоугольники:{S_mid:.4f}   ошибка = {abs(S_mid - S_true):.4f}")
print(f"трапеции:              {S_trap:.4f}   ошибка = {abs(S_trap - S_true):.4f}")


# ── 3. Проверка через numpy.trapezoid (или trapz) ─────────
# В новых версиях NumPy: np.trapezoid; в старых: np.trapz
try:
    S_np = np.trapezoid(v, t)
except AttributeError:
    S_np = np.trapz(v, t)

print(f"\nNumPy trapezoid: {S_np:.4f}")


# ── 4. Сходимость при уменьшении шага ──────────────────────
print("\nСходимость (ошибка vs h):")
print(f"{'h':>8} | {'левые':>10} | {'правые':>10} | {'трапеции':>10}")
print("-" * 50)

for h_test in [1.0, 0.5, 0.25, 0.125, 0.0625]:
    t_test = np.arange(0.0, 5.0 + h_test / 2, h_test)
    v_test = 2 * t_test + 1
    e_l = abs(rect_left(v_test, h_test) - S_true)
    e_r = abs(rect_right(v_test, h_test) - S_true)
    e_t = abs(trapezoid(v_test, h_test) - S_true)
    print(f"{h_test:>8.4f} | {e_l:>10.5f} | {e_r:>10.5f} | {e_t:>10.5f}")


# ── 5. Визуализация ────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(13, 9))
t_fine = np.linspace(0, 5, 200)
v_fine = 2 * t_fine + 1

def draw_rects(ax, t, v, mode, title, color):
    ax.plot(t_fine, v_fine, 'k-', lw=1, label='истина')
    for i in range(len(t) - 1):
        if mode == 'left':
            ax.fill_between([t[i], t[i+1]], 0, [v[i], v[i]],
                            color=color, alpha=0.4, edgecolor='k')
        elif mode == 'right':
            ax.fill_between([t[i], t[i+1]], 0, [v[i+1], v[i+1]],
                            color=color, alpha=0.4, edgecolor='k')
        elif mode == 'mid':
            mid_h = 0.5 * (v[i] + v[i+1])
            ax.fill_between([t[i], t[i+1]], 0, [mid_h, mid_h],
                            color=color, alpha=0.4, edgecolor='k')
    ax.set_title(title)
    ax.set_xlabel('t, с')
    ax.set_ylabel('v(t), м/с')
    ax.grid(True, alpha=0.3)

draw_rects(axes[0, 0],t,v,'left', f'Левые прямоугольники,S = {S_left:.3f}','steelblue')
draw_rects(axes[0, 1],t,v,'right',f'Правые прямоугольники,S = {S_right:.3f}','coral')

# трапеции
ax = axes[1, 0]
ax.plot(t_fine, v_fine, 'k-', lw=1, label='истина')
for i in range(len(t) - 1):
    ax.fill_between([t[i], t[i+1]], [0, 0], [v[i], v[i+1]],
                    color='seagreen', alpha=0.4, edgecolor='k')
ax.set_title(f'Трапеции, S = {S_trap:.3f}')
ax.set_xlabel('t, с'); ax.set_ylabel('v(t), м/с'); ax.grid(True, alpha=0.3)

# сравнение сходимости
ax = axes[1, 1]
hs = [1.0, 0.5, 0.25, 0.125, 0.0625]
errs_l, errs_r, errs_t = [], [], []
for h_test in hs:
    t_test = np.arange(0.0, 5.0 + h_test / 2, h_test)
    v_test = 2 * t_test + 1
    errs_l.append(abs(rect_left(v_test, h_test) - S_true))
    errs_r.append(abs(rect_right(v_test, h_test) - S_true))
    errs_t.append(abs(trapezoid(v_test, h_test) - S_true))

ax.loglog(hs, errs_l, 'o-', label='левые (O(h))')
ax.loglog(hs, errs_r, 's-', label='правые (O(h))')
ax.loglog(hs, errs_t, '^-', label='трапеции (O(h²))')
ax.set_xlabel('шаг h')
ax.set_ylabel('ошибка')
ax.set_title('Сходимость методов')
ax.legend()
ax.grid(True, which='both', alpha=0.3)

plt.tight_layout()



# ── Задача 1. Сравнение методов на нескольких функциях ─────
def task1():
    # ── 1. Функции и точные интегралы ───────────────────────
    functions = [
        ('x', lambda x: x, 2.0),
        ('x^2', lambda x: x**2, 8 / 3),
        ('e^x', np.exp, np.exp(2) - 1)
    ]

    errors = {}

    # ── 2. Вычисление интегралов и ошибок ───────────────────
    for h in [0.1, 0.05]:
        errors[h] = []

        print(f"\nЗадача 1. Шаг h = {h}")

        for name, f, S_true in functions:
            x = np.arange(0.0, 2.0 + h / 2, h)
            y = f(x)

            S_left = rect_left(y, h)
            S_right = rect_right(y, h)
            S_mid = h * np.sum(f(x[:-1] + h / 2))
            S_trap = trapezoid(y, h)

            e_l = abs(S_left - S_true)
            e_r = abs(S_right - S_true)
            e_m = abs(S_mid - S_true)
            e_t = abs(S_trap - S_true)

            # Убираем погрешность округления чисел float
            e = np.array([e_l, e_r, e_m, e_t])
            e[e < 1e-12] = 0
            errors[h].append(e)

            print(f"\nФункция: {name} (точный интеграл: {S_true:.6f})")
            print(f"левые прямоугольники:  {S_left:.6f} ошибка = {e[0]:.6f}")
            print(f"правые прямоугольники: {S_right:.6f} ошибка = {e[1]:.6f}")
            print(f"средние прямоугольники:{S_mid:.6f} ошибка = {e[2]:.6f}")
            print(f"трапеции: {S_trap:.6f} ошибка = {e[3]:.6f}")

        # ── 3. Таблица абсолютных ошибок ────────────────────
        print(f"\nАбсолютные ошибки при h = {h}:")
        print(f"{'функция':>8} | {'левые':>10} | {'правые':>10} | {'средние':>10} | {'трапеции':>10}")
        print("-" * 60)

        for (name, f, S_true), e in zip(functions, errors[h]):
            print(f"{name:>8} | {e[0]:>10.6f} | {e[1]:>10.6f} | {e[2]:>10.6f} | {e[3]:>10.6f}")

    # ── 4. Сходимость при уменьшении шага ───────────────────
    print("\nВо сколько раз уменьшилась ошибка:")
    print(f"{'функция':>8} | {'левые':>10} | {'правые':>10} | {'средние':>10} | {'трапеции':>10}")
    print("-" * 60)

    for i, (name, f, S_true) in enumerate(functions):
        ratios = []

        for e1, e2 in zip(errors[0.1][i], errors[0.05][i]):
            if e2 != 0:
                ratios.append(f"{e1 / e2:.4f}")
            else:
                ratios.append("-")

        print(f"{name:>8} | {ratios[0]:>10} | {ratios[1]:>10} | {ratios[2]:>10} | {ratios[3]:>10}")


# ── Задача 2. Пройденный путь по зашумлённым данным ─────────
def task2():
    # ── 1. Таблица скорости ────────────────────────────────
    t = np.arange(0.0, 10.01, 0.5)
    h = t[1] - t[0]
    v = 3 + 2 * np.sin(np.pi * t / 5)

    S_true = 30.0

    rng = np.random.default_rng(7)
    noise = rng.normal(0, 1, len(v))
    v_noisy = v + 0.2 * noise
    v_noisy2 = v + 1.0 * noise

    print("\nТаблица скорости:")
    print(f"{'t':>8} | {'истина':>10} | {'шум 0.2':>10} | {'шум 1.0':>10}")
    print("-" * 50)

    for i in range(len(t)):
        print(f"{t[i]:>8.2f} | {v[i]:>10.4f} | {v_noisy[i]:>10.4f} | {v_noisy2[i]:>10.4f}")

    # ── 2. Метод трапеций ──────────────────────────────────
    S = trapezoid(v, h)
    S_noisy = trapezoid(v_noisy, h)
    S_noisy2 = trapezoid(v_noisy2, h)

    print(f"\nПройденный путь (точный: {S_true:.4f}):")
    print(f"{'случай':>18} | {'путь':>10} | {'ошибка':>10}")
    print("-" * 45)

    print(f"{'без шума':>18} | {S:>10.4f} | {abs(S - S_true):>10.4f}")
    print(f"{'шум 0.2':>18} | {S_noisy:>10.4f} | {abs(S_noisy - S_true):>10.4f}")
    print(f"{'шум 1.0':>18} | {S_noisy2:>10.4f} | {abs(S_noisy2 - S_true):>10.4f}")

    # ── 3. Теоретическая ошибка ────────────────────────────
    n = len(v)

    e1 = 0.2 * np.sqrt(n) * h
    e2 = 1.0 * np.sqrt(n) * h

    print("\nТеоретическая и фактическая ошибки:")
    print(f"шум 0.2: {e1:.4f}   фактическая = {abs(S_noisy - S_true):.4f}")
    print(f"шум 1.0: {e2:.4f}   фактическая = {abs(S_noisy2 - S_true):.4f}")

    # ── 4. Сглаживание скользящим средним ──────────────────
    v_smooth = np.convolve(
        np.pad(v_noisy, (1, 1), mode='edge'),
        np.ones(3) / 3,
        mode='valid'
    )

    S_smooth = trapezoid(v_smooth, h)

    print("\nСглаживание (окно 3, шум 0.2):")
    print(f"до сглаживания:    {S_noisy:.4f}   ошибка = {abs(S_noisy - S_true):.4f}")
    print(f"после сглаживания: {S_smooth:.4f}   ошибка = {abs(S_smooth - S_true):.4f}")

    # ── 5. Визуализация ────────────────────────────────────
    plt.figure(figsize=(10, 6))

    plt.plot(t, v, 'k-', label='истинная скорость')
    plt.plot(t, v_noisy, 'o-', label='шумная скорость (σ = 0.2)')
    plt.plot(t, v_smooth, 's-', label='сглаженная скорость')

    plt.xlabel('t, с')
    plt.ylabel('v(t), м/с')
    plt.title('Скорость с шумом и сглаживание')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

def main():
    print("\nЗадача 1")
    task1()

    print("\nЗадача 2")
    task2()
    
    plt.show()

if __name__ in "__main__":
    main()
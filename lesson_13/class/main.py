import matplotlib.pyplot as plt
import numpy as np

# ── 1. Синтетические шумные данные ─────────────────────────
# Истинная зависимость: y = 2.5x + 1.0, шум σ = 2.0
rng = np.random.default_rng(42)
n = 50
x = rng.uniform(0, 10, n)
y_true = 2.5 * x + 1.0
y = y_true + rng.normal(0, 2.0, n)


# ── 2. МНК для линейной модели (вручную) ───────────────────
def least_squares_linear(x, y):
    """
    Возвращает (a, b) для модели y = a*x + b по формулам нормальных уравнений.
    """
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x**2)
    b = (sum_y - a * sum_x) / n
    return a, b


a, b = least_squares_linear(x, y)
print(f"МНК (вручную): y = {a:.4f} x + {b:.4f}")

# ── 3. Проверка через numpy.polyfit ────────────────────────
coef = np.polyfit(x, y, deg=1)  # [наклон, сдвиг]
print(f"numpy.polyfit: y = {coef[0]:.4f} x + {coef[1]:.4f}")
print(f"Совпадает: {np.allclose([a, b], coef)}")

# ── 4. Прогноз, остатки, метрики ───────────────────────────
y_pred = a * x + b
residuals = y - y_pred

ss_res = np.sum(residuals**2)
ss_tot = np.sum((y - y.mean()) ** 2)
r2 = 1 - ss_res / ss_tot
rmse = np.sqrt(ss_res / n)

print(f"\nR² = {r2:.4f}")
print(f"RMSE = {rmse:.4f} (истинный шум σ = 2.0)")
print(f"max |остаток| = {np.max(np.abs(residuals)):.4f}")

# ── 5. Графики: данные + прямая, и остатки ─────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# левый: точки и прямая
axes[0].scatter(x, y, alpha=0.6, color="steelblue", label="наблюдения")
axes[0].plot(x, y_pred, "r-", lw=2, label=f"МНК: y = {a:.3f}x + {b:.3f}")
axes[0].plot(x, y_true, "g--", lw=1, alpha=0.7, label="истина:y = 2.5x + 1")
axes[0].set_xlabel("x")
axes[0].set_ylabel("y")
axes[0].set_title(f"Линейная аппроксимация, R² = {r2:.4f}")
axes[0].grid(True, alpha=0.3)
axes[0].legend()

# правый: остатки от прогноза
axes[1].scatter(y_pred, residuals, alpha=0.6, color="crimson")
axes[1].axhline(0, color="black", lw=1, linestyle="--")
axes[1].set_xlabel("прогноз ŷ")
axes[1].set_ylabel("остаток y − ŷ")
axes[1].set_title("График остатков")
axes[1].grid(True, alpha=0.3)

plt.tight_layout()


def task1():
    rng = np.random.default_rng(0)
    n = 30
    x = rng.uniform(0, 10, n)
    y_true = 3.0 * x + 2.0
    y = y_true + rng.normal(0, 1.5, n)

    outlier_idx = 15
    y[outlier_idx] += 20.0

    a_out, b_out = least_squares_linear(x, y)
    y_pred_out = a_out * x + b_out
    res_out = y - y_pred_out
    r2_out = 1 - np.sum(res_out**2) / np.sum((y - np.mean(y)) ** 2)
    rmse_out = np.sqrt(np.sum(res_out**2) / n)

    x_clean = np.delete(x, outlier_idx)
    y_clean = np.delete(y, outlier_idx)
    y_true_clean = np.delete(y_true, outlier_idx)
    a_clean, b_clean = least_squares_linear(x_clean, y_clean)
    y_pred_clean = a_clean * x_clean + b_clean
    res_clean = y_clean - y_pred_clean
    r2_clean = 1 - np.sum(res_clean**2) / np.sum((y_clean - np.mean(y_clean)) ** 2)
    rmse_clean = np.sqrt(np.sum(res_clean**2) / len(x_clean))

    print("\nЗАДАЧА 1: Сравнение результатов")
    print(f"{'Случай':<15} | {'a':<8} | {'b':<8} | {'R²':<8} | {'RMSE':<8}")
    print("-" * 57)
    print(f"{'С выбросом':<15} | {a_out:<8.4f} | {b_out:<8.4f} | {r2_out:<8.4f} | {rmse_out:<8.4f}")
    print(f"{'Без выброса':<15} | {a_clean:<8.4f} | {b_clean:<8.4f} | {r2_clean:<8.4f} | {rmse_clean:<8.4f}")

    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    fig.suptitle("Задача 1: Линейная аппроксимация с выбросом", fontsize=14)

    axes[0, 0].scatter(x, y, alpha=0.6, color="steelblue", label="наблюдения")
    axes[0, 0].scatter(x[outlier_idx], y[outlier_idx], color="black", s=80, zorder=5, label="Выброс (i=15)")
    axes[0, 0].plot(x, y_pred_out, "r-", lw=2, label="МНК")
    axes[0, 0].plot(x, y_true, "g--", lw=1, alpha=0.7, label="Истина")
    axes[0, 0].set_title("Прямая с выбросом")
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].legend()

    axes[0, 1].scatter(y_pred_out, res_out, alpha=0.7, color="crimson", label="Обычные точки")
    axes[0, 1].scatter(y_pred_out[outlier_idx], res_out[outlier_idx], color="black", s=80, zorder=5, label="Выброс (i=15)")
    axes[0, 1].axhline(0, color="black", lw=1, linestyle="--")
    axes[0, 1].set_title("Остатки (с выбросом)")
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].legend()

    axes[1, 0].scatter(x_clean, y_clean, alpha=0.6, color="steelblue", label="наблюдения")
    axes[1, 0].plot(x_clean, y_pred_clean, "r-", lw=2, label="МНК")
    axes[1, 0].plot(x_clean, y_true_clean, "g--", lw=1, alpha=0.7, label="Истина")
    axes[1, 0].set_title("Прямая без выброса")
    axes[1, 0].grid(True, alpha=0.3)
    axes[1, 0].legend()

    axes[1, 1].scatter(y_pred_clean, res_clean, alpha=0.7, color="steelblue")
    axes[1, 1].axhline(0, color="black", lw=1, linestyle="--")
    axes[1, 1].set_title("Остатки (без выброса)")
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()

def task2():
    rng = np.random.default_rng(1)
    n = 40
    x = rng.uniform(-5, 5, n)
    y_true = 0.5 * x**2 + x + 3.0
    y = y_true + rng.normal(0, 1.0, n)

    x_line = np.linspace(-5, 5, 200)
    y_true_line = 0.5 * x_line**2 + x_line + 3.0

    ss_tot = np.sum((y - np.mean(y)) ** 2)

    a1, b1 = least_squares_linear(x, y)
    y_pred1 = a1 * x + b1
    res1 = y - y_pred1
    r2_1 = 1 - np.sum(res1**2) / ss_tot
    rmse_1 = np.sqrt(np.sum(res1**2) / n)

    coef2 = np.polyfit(x, y, deg=2)
    y_pred2 = np.polyval(coef2, x)
    res2 = y - y_pred2
    r2_2 = 1 - np.sum(res2**2) / ss_tot
    rmse_2 = np.sqrt(np.sum(res2**2) / n)

    coef3 = np.polyfit(x, y, deg=3)
    y_pred3 = np.polyval(coef3, x)
    res3 = y - y_pred3
    r2_3 = 1 - np.sum(res3**2) / ss_tot
    rmse_3 = np.sqrt(np.sum(res3**2) / n)

    print("\nЗАДАЧА 2: Выбор модели")
    print(f"{'Модель':<15} | {'R²':<8} | {'RMSE':<8} | {'Коэффициенты'}")
    print("-" * 68)
    print(f"{'Линейная':<15} | {r2_1:<8.4f} | {rmse_1:<8.4f} | {a1:.4f}, {b1:.4f}")
    print(f"{'Квадратичная':<15} | {r2_2:<8.4f} | {rmse_2:<8.4f} | {coef2[0]:.4f}, {coef2[1]:.4f}, {coef2[2]:.4f}")
    print(f"{'Кубическая':<15} | {r2_3:<8.4f} | {rmse_3:<8.4f} | {coef3[0]:.4f}, {coef3[1]:.4f}, {coef3[2]:.4f}, {coef3[3]:.4f}")
    print(f"{'Истина':<15} | {'—':<8} | {'1.0000':<8} | 0.5000, 1.0000, 3.0000")

    fig, axes = plt.subplots(2, 2, figsize=(12, 9))
    fig.suptitle("Задача 2: Выбор модели (линейная, квадратичная, кубическая)", fontsize=14)

    axes[0, 0].scatter(x, y, alpha=0.6, color="steelblue", label="Наблюдения")
    axes[0, 0].plot(x_line, y_true_line, "k--", lw=1.5, label="Истина")
    axes[0, 0].plot(x_line, a1 * x_line + b1, "r-", lw=2, label=f"Линейная (R²={r2_1:.2f})")
    axes[0, 0].plot(x_line, np.polyval(coef2, x_line), "g-", lw=2, label=f"Квадратичная (R²={r2_2:.2f})")
    axes[0, 0].plot(x_line, np.polyval(coef3, x_line), "m:", lw=2, label=f"Кубическая (R²={r2_3:.2f})")
    axes[0, 0].set_title("Сравнение моделей")
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].legend()

    axes[0, 1].scatter(y_pred1, res1, alpha=0.7, color="crimson")
    axes[0, 1].axhline(0, color="black", lw=1, linestyle="--")
    axes[0, 1].set_title(f"Остатки: Линейная (RMSE = {rmse_1:.2f})")
    axes[0, 1].grid(True, alpha=0.3)

    axes[1, 0].scatter(y_pred2, res2, alpha=0.7, color="steelblue")
    axes[1, 0].axhline(0, color="black", lw=1, linestyle="--")
    axes[1, 0].set_title(f"Остатки: Квадратичная (RMSE = {rmse_2:.2f})")
    axes[1, 0].grid(True, alpha=0.3)

    axes[1, 1].scatter(y_pred3, res3, alpha=0.7, color="steelblue")
    axes[1, 1].axhline(0, color="black", lw=1, linestyle="--")
    axes[1, 1].set_title(f"Остатки: Кубическая (RMSE = {rmse_3:.2f})")
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()


def main():
    task1()

    task2()
    plt.show()


if __name__ == "__main__":
    main()


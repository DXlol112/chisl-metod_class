import numpy as np
import matplotlib.pyplot as plt


def least_squares_linear(x, y):
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x**2)
    b = (sum_y - a * sum_x) / n
    return a, b


def metrics(y, y_pred):
    ss_res = np.sum((y - y_pred)**2)
    ss_tot = np.sum((y - y.mean())**2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(y))
    return r2, rmse


def task1():
    rng = np.random.default_rng(3)
    x = rng.uniform(0, 10, 25)
    noise = np.concatenate((rng.normal(0, 0.5, 10), rng.normal(0, 3.0, 15)))
    y = 4*x - 1 + noise

    a, b = least_squares_linear(x, y)
    y_pred = a*x + b
    r2, rmse = metrics(y, y_pred)

    w = 1 / np.concatenate((np.full(10, 0.5), np.full(15, 3.0)))**2
    sum_w = np.sum(w)
    sum_wx = np.sum(w*x)
    sum_wy = np.sum(w*y)
    sum_wxx = np.sum(w*x**2)
    sum_wxy = np.sum(w*x*y)
    a_w = (sum_w * sum_wxy - sum_wx * sum_wy) / (sum_w * sum_wxx - sum_wx**2)
    b_w = (sum_wy - a_w * sum_wx) / sum_w
    y_pred_w = a_w*x + b_w
    r2_w, rmse_w = metrics(y, y_pred_w)

    print(f"{'Метод':<17} | {'a':>8} | {'b':>8} | {'R²':>8} | {'RMSE':>8}")
    print(f"{'Обычный МНК':<17} | {a:8.4f} | {b:8.4f} | {r2:8.4f} | {rmse:8.4f}")
    print(f"{'Взвешенный МНК':<17} | {a_w:8.4f} | {b_w:8.4f} | {r2_w:8.4f} | {rmse_w:8.4f}")
    print(f"{'Истина':<17} | {4:8.4f} | {-1:8.4f} | {'—':>8} | {'—':>8}")
    print(f"Совпадение обычного МНК с polyfit: {np.allclose([a, b], np.polyfit(x, y, 1))}")
    print(f"Совпадение взвешенного МНК с polyfit: {np.allclose([a_w, b_w], np.polyfit(x, y, 1, w=np.sqrt(w)))}")

    xs = np.linspace(0, 10, 200)
    fig, axes = plt.subplots(1, 3, figsize=(14, 4))
    axes[0].scatter(x[:10], y[:10], marker="o", label="σ = 0.5")
    axes[0].scatter(x[10:], y[10:], marker="x", label="σ = 3.0")
    axes[0].plot(xs, a*xs + b, "b-", label="Обычный МНК")
    axes[0].plot(xs, a_w*xs + b_w, "r-.", label="Взвешенный МНК")
    axes[0].plot(xs, 4*xs - 1, "k:", label="Истина")
    axes[0].set(xlabel="x", ylabel="y", title="Линейные модели")
    axes[0].legend()

    for ax, pred, title in zip(axes[1:], [y_pred, y_pred_w], ["Обычный МНК", "Взвешенный МНК"]):
        residuals = y - pred
        ax.scatter(pred[:10], residuals[:10], marker="o", label="σ = 0.5")
        ax.scatter(pred[10:], residuals[10:], marker="x", label="σ = 3.0")
        ax.axhline(0, color="black", linestyle="--")
        ax.set(xlabel="Прогноз", ylabel="Остаток", title=title)
        ax.legend()

    for ax in axes:
        ax.grid(True)
    fig.tight_layout()


def task2():
    rng = np.random.default_rng(4)
    x = rng.uniform(-3, 3, 50)
    # N(0, 2): дисперсия равна 2, стандартное отклонение равно sqrt(2).
    y = x**3 - 2*x**2 + x + 5 + rng.normal(0, np.sqrt(2), 50)

    xs = np.linspace(-3, 3, 200)
    fig, axes = plt.subplots(2, 2, figsize=(11, 8))
    axes[0, 0].scatter(x, y, color="black", s=20, label="Наблюдения")
    residual_axes = {1: axes[0, 1], 3: axes[1, 0], 5: axes[1, 1]}
    styles = ["-", "-", "-", "--", ":"]

    print(f"{'Степень':>7} | {'R²':>8} | {'RMSE':>8} | {'Совпадает с истиной?':<20} | Коэффициенты")
    for degree in range(1, 6):
        coef = np.polyfit(x, y, degree)
        y_pred = np.polyval(coef, x)
        r2, rmse = metrics(y, y_pred)
        values = ", ".join(f"{c:.4f}" for c in coef)
        true_model = "x³ - 2x² + x + 5" if degree == 3 else "—"
        print(f"{degree:7} | {r2:8.4f} | {rmse:8.4f} | {true_model:<20} | {values}")
        axes[0, 0].plot(xs, np.polyval(coef, xs), styles[degree - 1], label=f"Степень {degree}")

        if degree in residual_axes:
            ax = residual_axes[degree]
            ax.scatter(y_pred, y - y_pred)
            ax.axhline(0, color="black", linestyle="--")
            ax.set(xlabel="Прогноз", ylabel="Остаток", title=f"Остатки, степень {degree}")

        if degree == 3:
            prediction3 = np.polyval(coef, 4)
        if degree == 5:
            prediction5 = np.polyval(coef, 4)

    print("Истинные коэффициенты степени 3: 1, -2, 1, 5")
    print(f"При x = 4: степень 3 = {prediction3:.4f}, степень 5 = {prediction5:.4f}, истина = {4**3 - 2*4**2 + 4 + 5}")

    axes[0, 0].set(xlabel="x", ylabel="y", title="Полиномиальные модели")
    axes[0, 0].legend()
    for ax in axes.flat:
        ax.grid(True)
    fig.tight_layout()


def task3():
    rng = np.random.default_rng(5)
    n = 100
    x1 = rng.uniform(0, 5, n)
    x2 = rng.uniform(0, 5, n)
    y = 2*x1 + 3*x2 + 4 + rng.normal(0, 1, n)

    X = np.column_stack([np.ones(n), x1, x2])
    beta = np.linalg.solve(X.T @ X, X.T @ y)
    beta_numpy = np.linalg.lstsq(X, y, rcond=None)[0]
    truth = [4, 2, 3]

    print(f"{'Коэффициент':<11} | {'МНК':>8} | {'NumPy':>8} | {'Истина':>8} | {'Ошибка':>8}")
    for i in range(3):
        print(f"{'β' + str(i):<11} | {beta[i]:8.4f} | {beta_numpy[i]:8.4f} | {truth[i]:8.4f} | {abs(beta[i] - truth[i]):8.4f}")
    print(f"Совпадение методов: {np.allclose(beta, beta_numpy)}")

    y_pred = X @ beta
    r2, rmse = metrics(y, y_pred)
    print(f"R² = {r2:.4f}")
    print(f"RMSE = {rmse:.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].scatter(y_pred, y)
    limits = [min(y.min(), y_pred.min()), max(y.max(), y_pred.max())]
    axes[0].plot(limits, limits, "k--", label="y = прогноз")
    axes[0].set(xlabel="Прогноз", ylabel="Наблюдение", title="Прогноз и наблюдение")
    axes[0].legend()
    axes[1].scatter(y_pred, y - y_pred)
    axes[1].axhline(0, color="black", linestyle="--")
    axes[1].set(xlabel="Прогноз", ylabel="Остаток", title="График остатков")

    for ax in axes:
        ax.grid(True)
    fig.tight_layout()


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

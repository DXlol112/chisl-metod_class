import matplotlib.pyplot as plt
import numpy as np


def forward_diff(y, h):
    """Правая разность: (y[i+1] - y[i]) / h."""
    res = np.full_like(y, np.nan)
    res[:-1] = (y[1:] - y[:-1]) / h
    return res


def backward_diff(y, h):
    """Левая разность: (y[i] - y[i-1]) / h."""
    res = np.full_like(y, np.nan)
    res[1:] = (y[1:] - y[:-1]) / h
    return res


def central_diff(y, h):
    """Центральная разность: (y[i+1] - y[i-1]) / (2h)."""
    res = np.full_like(y, np.nan)
    res[1:-1] = (y[2:] - y[:-2]) / (2 * h)
    return res


def task_1():
    def calc_errors(h):
        t = np.arange(0.0, np.pi + 1e-9, h)
        f = np.sin(t)
        df_true = np.cos(t)

        df_fwd = forward_diff(f, h)
        df_bwd = backward_diff(f, h)
        df_cen = central_diff(f, h)

        mask = ~np.isnan(df_cen)
        err_fwd = np.abs(df_fwd[mask] - df_true[mask]).mean()
        err_bwd = np.abs(df_bwd[mask] - df_true[mask]).mean()
        err_cen = np.abs(df_cen[mask] - df_true[mask]).mean()

        return t, f, df_true, df_fwd, df_bwd, df_cen, (err_fwd, err_bwd, err_cen)

    # ── 1–3. Шаг h = 0.1 и таблица средних абсолютных ошибок ──────────────────
    h1 = 0.1
    t, f, df_true, df_fwd, df_bwd, df_cen, errs_01 = calc_errors(h1)

    print("Пункты 1–3")
    print(f"{'Схема':<15} | {'Средняя абс. ошибка':<22} | {'Порядок (теория)'}")
    print("-" * 60)
    print(f"{'Правая':<15} | {errs_01[0]:<22.6f} | O(h)")
    print(f"{'Левая':<15} | {errs_01[1]:<22.6f} | O(h)")
    print(f"{'Центральная':<15} | {errs_01[2]:<22.6f} | O(h^2)")

    # ── 4. Уменьшение шага в 2 раза (h = 0.05) ────────────────────────────────
    h2 = 0.05
    _, _, _, _, _, _, errs_005 = calc_errors(h2)

    print("\nПункт 4.")
    names = ["Правая", "Левая", "Центральная"]
    for name, e1, e2 in zip(names, errs_01, errs_005):
        print(f"{name:<12}: ошибка = {e2:.6f} (уменьшилась в {e1 / e2:.2f} раза)")

    # ── 5. Серия шагов и график в log-log ─────────────────────────────────────
    hs = np.array([0.2, 0.1, 0.05, 0.025])
    err_list = [calc_errors(h)[6] for h in hs]
    err_fwd_arr = np.array([e[0] for e in err_list])
    err_bwd_arr = np.array([e[1] for e in err_list])
    err_cen_arr = np.array([e[2] for e in err_list])


    slope_fwd = np.polyfit(np.log(hs), np.log(err_fwd_arr), 1)[0]
    slope_bwd = np.polyfit(np.log(hs), np.log(err_bwd_arr), 1)[0]
    slope_cen = np.polyfit(np.log(hs), np.log(err_cen_arr), 1)[0]

    print("\nПункт 5.:")
    print(f"Правая разность:      {slope_fwd:.3f} (теория: 1.0)")
    print(f"Левая разность:       {slope_bwd:.3f} (теория: 1.0)")
    print(f"Центральная разность: {slope_cen:.3f} (теория: 2.0)")

    # Построение графиков
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # График 1: Производные при h = 0.1
    axes[0].plot(t, df_true, "k-", lw=1.5, label="Эталон cos(t)")
    axes[0].plot(t, df_fwd, "g^", ms=5, label="Правая разность")
    axes[0].plot(t, df_bwd, "bv", ms=5, label="Левая разность")
    axes[0].plot(t, df_cen, "ro", ms=4, label="Центральная")
    axes[0].set_title("Производная sin(t) при h = 0.1")
    axes[0].set_xlabel("t")
    axes[0].set_ylabel("f'(t)")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    # График 2: Ошибка vs h в log-log
    axes[1].loglog(hs, err_fwd_arr, "g^-", label=f"Правая (наклон ≈ {slope_fwd:.2f})")
    axes[1].loglog(hs, err_bwd_arr, "bv--", label=f"Левая (наклон ≈ {slope_bwd:.2f})")
    axes[1].loglog(hs, err_cen_arr, "ro-", label=f"Центральная (наклон ≈ {slope_cen:.2f})")
    axes[1].set_title("Зависимость ошибки от шага (log-log)")
    axes[1].set_xlabel("Шаг h")
    axes[1].set_ylabel("Средняя абсолютная ошибка")
    axes[1].legend()
    axes[1].grid(True, which="both", alpha=0.3)

    plt.tight_layout()
    plt.show()


def main():
    task_1()


if __name__ == "__main__":
    main()

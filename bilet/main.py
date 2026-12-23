import math
import matplotlib.pyplot as plt

def task1():
    f = lambda x: math.exp(x) - 3 * x

    for a, b in [(0.640,0.7984), (1.241,2.4404)]:
        c = (a + b) / 2

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

        rounded = round(c, 3)
        absolute = abs(c - rounded)
        relative = absolute / abs(c)

        print(f"Новый интервал {a, b}")
        print(f"Приближение {rounded:.3f}")
        print(f"Абсолютная ошибка округления {absolute}")
        print(f"Относительная ошибка округления {relative}")

        plt.scatter(c, f(c), color="red", zorder=3)

    x = [i / 100 for i in range(201)]
    plt.plot(x, [f(t) for t in x], label="f(x) = exp(x) - 3x")
    plt.axhline(0, color="black")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid()
    plt.legend()
    plt.show()
        

def main():
    task1()


if __name__ == "__main__":
    main()
# Численные методы

Этот репозиторий заменяет тетрадь: здесь собраны конспекты занятий, домашние работы и материалы по предмету **«Численные методы»**.

## Оглавление

| Занятие | Конспект | Практическая | Домашняя работа |
| :---: | :---: | :---: | :---: |
| 1 | [Введение в численные методы](lesson_01/class/lecture.md) | [Абсолютная и относительная погрешности](lesson_01/class/practic/report.md) | [Верные цифры и расчёт погрешностей](lesson_01/hw/hw.md) |
| 2 | [Абсолютная и относительная погрешность, округление и накопление ошибки](lesson_02/class/lecture.md) | [Потеря точности при вычитании близких чисел](lesson_02/class/practic/report.md) | [Погрешности, округление и накопление ошибки](lesson_02/hw/report.md) |
| 3 | [Устойчивость алгоритма и постановка эксперимента](lesson_03/class/lecture.md) | [Массивы NumPy, изменение формы, срезы и булевы маски](lesson_03/class/practic/report.md) | [Отчёт по домашним заданиям](lesson_03/hw/report.md) |
| 4 | [NumPy: массивы, формы, типы данных и базовые операции](lesson_04/class/lecture.md) | [Примеры NumPy](lesson_04/class/lecture-examples.md) · [Векторизация и сравнение производительности](lesson_04/class/main.py) | [15 задач по NumPy](lesson_04/hw/hw.md) |
| 5 | [Сравнение циклов Python и NumPy](lesson_05/class/lecture.md) | [Скрипт для сравнения и задачи](lesson_05/class/cycles-vs-NumPy.md) | [Отчёт о замерах](lesson_05/hw/hw.md) |
| 6 | [Замер времени и памяти, визуализация с Matplotlib](lesson_06/class/lecture.md) | [Задачи на отработку](lesson_06/class/lecture.md#часть-5-задачи-на-отработку) | — |
| 7 | [Матрицы, линейная алгебра и визуализация данных](lesson_07/class/lecture.md) | [Преобразование набора точек матрицей](lesson_07/class/lecture.md#4-практическая-часть-преобразование-набора-точек-матрицей) | — |
| 8 | [Локализация корня и метод половинного деления](lesson_08/class/lecture.md) | [Бисекция с журналом итераций](lesson_08/class/lecture.md#4-практическая-часть-реализация-с-журналом-итераций) | [Отчёт по бисекции](lesson_08/hw/report.md) · [Код](lesson_08/hw/main.py) |
| 9 | [Метод Ньютона и метод секущих](lesson_09/class/lecture.md) | [Отчёт о практической работе](lesson_09/class/practic/practic_report.md) · [Код](lesson_09/class/practic/practice_main.py) | [Метод Ньютона и метод секущих](lesson_09/hw/hw.md) · [Код](lesson_09/hw/main.py) |
| 10 | [СЛАУ и метод Гаусса](lesson_10/class/lecture.md) | [Решение СЛАУ методом Гаусса на Python](lesson_10/class/practic/main.py) | [СЛАУ и метод Гаусса](lesson_10/hw/hw.md) · [Код](lesson_10/hw/main.py) |
| 11 | [Итерационный метод Якоби для решения СЛАУ](lesson_11/class/lecture.md) | [Решение СЛАУ методом Якоби на Python](lesson_11/class/main.py) | [Метод Якоби](lesson_11/hw/hw.md) · [Код](lesson_11/hw/main.py) |
| 12 | [Интерполяция по табличным данным](lesson_12/class/lecture.md) | [Линейная интерполяция и полином Лагранжа на Python](lesson_12/class/lecture.md#5-практическая-часть-реализация-обоих-методов) · [Отчёт](lesson_12/class/practic/report.md) · [Код](lesson_12/class/practic/main.py) | [Интерполяция по табличным данным](lesson_12/hw/hw.md) · [Код](lesson_12/hw/main.py) |
| 13 | [Аппроксимация и метод наименьших квадратов](lesson_13/class/lecture.md) | [Линейная аппроксимация методом наименьших квадратов](lesson_13/class/practic/main.py) | [Аппроксимация и метод наименьших квадратов](lesson_13/hw/hw.md) · [Код](lesson_13/hw/main.py) |
| 14 | — | [Обработка телеметрии](lesson_14/process.py) · [Данные](lesson_14/telemetry.csv) | — |
| 15 | [Численное дифференцирование по табличным данным](lesson_15/class/lecture.md) | [Численное дифференцирование](lesson_15/class/practic/main.py) | — |
| 16 | [Методы прямоугольников и трапеций](lesson_16/class/lecture.md) | [Численное интегрирование по табличным данным](lesson_16/class/practic/main.py) | — |

## Структура

```text
.
├── assets/
│   ├── lesson_02/
│   │   └── task14_error.png
│   ├── lesson_03/
│   │   ├── task-06-error.png
│   │   ├── task-09-error.png
│   │   └── task-12-error.png
│   ├── lesson_08/
│   │   ├── task-2-roots.png
│   │   └── task-3-accuracy.png
│   ├── lesson_09/
│   │   ├── task-1-function-plot.png
│   │   └── task-2-function-plot.png
│   ├── lesson_11/
│   │   ├── task-1-n20.png
│   │   ├── task-1-n50.png
│   │   └── task-2-convergence.png
│   ├── lesson_12/
│   │   ├── task-1-interpolation.png
│   │   ├── task-2-interpolation.png
│   │   └── task-3-interpolation.png
│   └── lesson_13/
│       ├── task-1-plots.png
│       ├── task-2-plots.png
│       └── task-3-plots.png
├── lesson_01/
│   ├── class/
│   │   ├── practic/
│   │   │   ├── main.py
│   │   │   └── report.md
│   │   └── lecture.md
│   └── hw/
│       ├── hw.md
│       └── main.py
├── lesson_02/
│   ├── class/
│   │   ├── practic/
│   │   │   ├── main.py
│   │   │   └── report.md
│   │   └── lecture.md
│   └── hw/
│       ├── main.py
│       └── report.md
├── lesson_03/
│   ├── class/
│   │   ├── practic/
│   │   │   ├── main.py
│   │   │   └── report.md
│   │   └── lecture.md
│   └── hw/
│       ├── main.py
│       └── report.md
├── lesson_04/
│   ├── class/
│   │   ├── lecture-examples.md
│   │   ├── lecture.md
│   │   └── main.py
│   └── hw/
│       ├── hw.md
│       └── main.py
├── lesson_05/
│   ├── class/
│   │   ├── cycles-vs-NumPy.md
│   │   └── lecture.md
│   └── hw/
│       ├── hw.md
│       └── main.py
├── lesson_06/
│   └── class/
│       └── lecture.md
├── lesson_07/
│   └── class/
│       └── lecture.md
├── lesson_08/
│   ├── class/
│   │   └── lecture.md
│   └── hw/
│       ├── main.py
│       └── report.md
├── lesson_09/
│   ├── class/
│   │   ├── practic/
│   │   │   ├── practic_report.md
│   │   │   └── practice_main.py
│   │   └── lecture.md
│   └── hw/
│       ├── hw.md
│       └── main.py
├── lesson_10/
│   ├── class/
│   │   ├── practic/
│   │   │   └── main.py
│   │   └── lecture.md
│   └── hw/
│       ├── hw.md
│       └── main.py
├── lesson_11/
│   ├── class/
│   │   ├── lecture.md
│   │   └── main.py
│   └── hw/
│       ├── hw.md
│       └── main.py
├── lesson_12/
│   ├── class/
│   │   ├── practic/
│   │   │   ├── assets/
│   │   │   │   ├── task1_plot.png
│   │   │   │   └── task2_plot.png
│   │   │   ├── main.py
│   │   │   └── report.md
│   │   └── lecture.md
│   └── hw/
│       ├── hw.md
│       └── main.py
├── lesson_13/
│   ├── class/
│   │   ├── practic/
│   │   │   └── main.py
│   │   └── lecture.md
│   └── hw/
│       ├── hw.md
│       └── main.py
├── lesson_14/
│   ├── process.py
│   └── telemetry.csv
├── lesson_15/
│   └── class/
│       ├── practic/
│       │   └── main.py
│       └── lecture.md
├── lesson_16/
│   └── class/
│       ├── practic/
│       │   └── main.py
│       └── lecture.md
├── .gitignore
├── LICENSE
└── README.md
```

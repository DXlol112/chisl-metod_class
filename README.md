# Численные методы

Этот репозиторий заменяет тетрадь: здесь собраны конспекты занятий, домашние работы и материалы по предмету **«Численные методы»**.

## Лекции

| № | Тема |
| :---: | --- |
| 1 | [Введение в численные методы](lesson_01/class/lecture.md) |
| 2 | [Абсолютная и относительная погрешность, округление и накопление ошибки](lesson_02/class/lecture.md) |
| 3 | [Устойчивость алгоритма и постановка эксперимента](lesson_03/class/lecture.md) |
| 4 | [NumPy: массивы, формы, типы данных и базовые операции](lesson_04/class/lecture.md) · [Примеры](lesson_04/class/lecture-examples.md) |
| 5 | [Сравнение циклов Python и NumPy](lesson_05/class/lecture.md) |
| 6 | [Замер времени и памяти, визуализация с Matplotlib](lesson_06/class/lecture.md) |
| 7 | [Матрицы, линейная алгебра и визуализация данных](lesson_07/class/lecture.md) |
| 8 | [Локализация корня и метод половинного деления](lesson_08/class/lecture.md) |
| 9 | [Метод Ньютона и метод секущих](lesson_09/class/lecture.md) |
| 10 | [СЛАУ и метод Гаусса](lesson_10/class/lecture.md) |
| 11 | [Итерационный метод Якоби для решения СЛАУ](lesson_11/class/lecture.md) |
| 12 | [Интерполяция по табличным данным](lesson_12/class/lecture.md) |

[Источник лекций](https://github.com/yaroslavrychikin-crypto/chisl-metod/tree/b6d6f0e218b3358dc17d7e076f2899111db71a58)

## Конспекты, практика и домашние работы

| Занятие | Конспект | Домашняя работа |
| :---: | :---: | :---: |
| 1 | [Абсолютная и относительная погрешности](lesson_01/class/report.md) | [Верные цифры и расчёт погрешностей](lesson_01/hw/hw.md) |
| 2 | [Потеря точности при вычитании близких чисел](lesson_02/class/report.md) | [Погрешности, округление и накопление ошибки](lesson_02/hw/report.md) |
| 3 | [Массивы NumPy, изменение формы, срезы и булевы маски](lesson_03/class/report.md) | [Отчёт по домашним заданиям](lesson_03/hw/report.md) |
| 4 | [Векторизация и сравнение производительности циклов и NumPy](lesson_04/class/main.py) | [15 задач по NumPy](lesson_04/hw/hw.md) |
| 5 | [Сравнение производительности циклов и NumPy](lesson_05/class/cycles-vs-NumPy.md) | [Отчёт о замерах](lesson_05/hw/hw.md) |
| 9 | [Конспект по методам Ньютона и секущих](lesson_09/class/newton-and-secant-methods.md) · [Практическая работа](lesson_09/class/practic_report.md) | — |
| 10 | [Решение СЛАУ методом Гаусса на Python](lesson_10/main.py) | — |
| 11 | [Решение СЛАУ методом Якоби на Python](lesson_11/class/main.py) | — |

## Структура

- `lesson_NN/class/lecture.md` — лекция с номером `NN`.
- `lesson_NN/class/` — материалы занятия и практические работы.
- `lesson_NN/hw/` — домашние работы.
- `assets/` — иллюстрации к отчётам.

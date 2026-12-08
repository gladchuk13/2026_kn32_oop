"""Проста перша програма, яку запропонував AI (Claude).

Вона вітає користувача, рахує квадрати чисел від 1 до 5
і виводить їх суму.
"""


def squares(n):
    """Повертає список квадратів чисел від 1 до n."""
    return [i * i for i in range(1, n + 1)]


def main():
    name = "Artem"
    print(f"Привіт, {name}! Це моя перша програма на Python.")

    values = squares(5)
    for number, square in enumerate(values, start=1):
        print(f"{number} у квадраті = {square}")

    print(f"Сума квадратів: {sum(values)}")


if __name__ == "__main__":
    main()

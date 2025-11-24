#!/usr/bin/env python3

from pair_class import Pair, make_pair


def main():
    print("=== Демонстрация перегруженных операторов класса Pair ===\n")

    try:
        p1 = Pair(1, 5)
        p2 = Pair(2, 7)
        p3 = Pair(1, 5)

        print("1. Созданные интервалы:")
        print(f"p1 = {p1}")
        print(f"p2 = {p2}")
        print(f"p3 = {p3}")

        print("\n2. Арифметические операции:")
        print(f"p1 + p2 = {p1 + p2}")
        print(f"p2 - p1 = {p2 - p1}")
        print(f"p1 * p2 = {p1 * p2}")
        print(f"p2 / p1 = {p2 / p1}")

        print("\n3. Операции сравнения:")
        print(f"p1 == p3: {p1 == p3}")
        print(f"p1 == p2: {p1 == p2}")
        print(f"p1 < p2: {p1 < p2}")
        print(f"p1 > p2: {p1 > p2}")
        print(f"p1 <= p3: {p1 <= p3}")
        print(f"p1 >= p2: {p1 >= p2}")

        print("\n4. Проверка принадлежности числа интервалу:")
        print(f"3 in p1: {3 in p1}")
        print(f"7 in p1: {7 in p1}")
        print(f"5 in p1: {5 in p1}")

        print("\n5. Использование функции make_pair:")
        p4 = make_pair(0, 10)
        print(f"make_pair(0, 10) = {p4}")
        print(f"5 in p4: {5 in p4}")

        print("\n6. Методы класса:")
        p5 = Pair(10, 20)
        print(f"p5.rangecheck(15): {p5.rangecheck(15)}")
        print(f"p5.rangecheck(25): {p5.rangecheck(25)}")

    except ValueError as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()

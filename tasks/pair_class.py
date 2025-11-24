#!/usr/bin/env python3


class Pair:
    def __init__(self, first: int, second: int) -> None:
        self.first: int = first
        self.second: int = second
        if self.first >= self.second:
            raise ValueError("Ошибка: first должен быть меньше second.")

    def read(self) -> None:
        self.first = int(input("Введите начало интервала (first): "))
        self.second = int(input("Введите конец интервала (second): "))
        if self.first >= self.second:
            raise ValueError("Ошибка: first должен быть меньше second.")

    def display(self) -> None:
        print(f"[{self.first}, {self.second})")

    def rangecheck(self, number: int) -> bool:
        return self.first <= number < self.second

    def __add__(self, other: "Pair") -> "Pair":
        return Pair(self.first + other.first, self.second + other.second)

    def __sub__(self, other: "Pair") -> "Pair":
        return Pair(self.first - other.first, self.second - other.second)

    def __mul__(self, other: "Pair") -> "Pair":
        return Pair(self.first * other.first, self.second * other.second)

    def __truediv__(self, other: "Pair") -> "Pair":
        if other.first == 0 or other.second == 0:
            raise ValueError("Ошибка: деление на ноль.")
        return Pair(self.first // other.first, self.second // other.second)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Pair):
            return NotImplemented
        return self.first == other.first and self.second == other.second

    def __lt__(self, other: "Pair") -> bool:
        return (self.second - self.first) < (other.second - other.first)

    def __le__(self, other: "Pair") -> bool:
        return (self.second - self.first) <= (other.second - other.first)

    def __gt__(self, other: "Pair") -> bool:
        return (self.second - self.first) > (other.second - other.first)

    def __ge__(self, other: "Pair") -> bool:
        return (self.second - self.first) >= (other.second - other.first)

    def __contains__(self, number: int) -> bool:
        return self.first <= number < self.second

    def __str__(self) -> str:
        return f"[{self.first}, {self.second})"

    def __repr__(self) -> str:
        return f"Pair({self.first}, {self.second})"


def make_pair(first: int, second: int) -> Pair:
    return Pair(first, second)

#!/usr/bin/env python3

from task_2.money_class import Money


def main() -> None:
    denominations_data = [
        {"10 рублей": 5},
        {"50 рублей": 3},
        {"100 рублей": 7},
        {"500 рублей": 2},
        {"1000 рублей": 1},
        {"5000 рублей": 4},
    ]

    print("=== Демонстрация класса Money ===\n")

    wallet = Money(8, denominations_data)

    print("1. Исходное состояние кошелька:")
    print(wallet)
    print(f"Размер (size): {wallet.size()}")
    print(f"Текущее количество (count): {wallet.get_count()}")

    print("\n2. Тестирование операции индексирования:")
    print(f"wallet[0] = {wallet[0]}")
    print(f"wallet[2] = {wallet[2]}")

    print("\n3. Изменение элементов через индексирование:")
    wallet[1] = {"200 рублей": 10}
    wallet[6] = {"2000 рублей": 2}
    print("После изменений:")
    print(wallet)
    print(f"Текущее количество (count): {wallet.get_count()}")

    print("\n4. Попытка обращения к несуществующему индексу:")
    try:
        print(wallet[10])
    except IndexError as e:
        print(f"Ошибка: {e}")

    print("\n5. Создание пустого кошелька:")
    empty_wallet = Money(5)
    print(empty_wallet)
    print(f"Размер: {empty_wallet.size()}")
    print(f"Количество: {empty_wallet.get_count()}")


if __name__ == "__main__":
    main()

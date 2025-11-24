#!/usr/bin/env python3

import pytest

from tasks.task_2.money_class import MAX_SIZE, Money


class TestMoney:
    def test_creation_with_initial_data(self) -> None:
        initial_data = [
            {"10 рублей": 5},
            {"50 рублей": 3},
            {"100 рублей": 7},
        ]
        money = Money(5, initial_data)
        assert money.size() == 5
        assert money.get_count() == 3

    def test_creation_empty(self) -> None:
        money = Money(10)
        assert money.size() == 10
        assert money.get_count() == 0

    def test_creation_exceeds_max_size(self) -> None:
        with pytest.raises(ValueError, match=f"Размер не может превышать {MAX_SIZE}"):
            Money(MAX_SIZE + 1)

    def test_getitem_valid_index(self) -> None:
        initial_data = [{"10 рублей": 5}, {"50 рублей": 3}]
        money = Money(5, initial_data)
        assert money[0] == {"10 рублей": 5}
        assert money[1] == {"50 рублей": 3}

    def test_getitem_invalid_index(self) -> None:
        money = Money(5)
        with pytest.raises(IndexError, match="Индекс вне диапазона"):
            _ = money[10]

    def test_setitem_valid_index(self) -> None:
        money = Money(5)
        money[0] = {"100 рублей": 2}
        assert money[0] == {"100 рублей": 2}
        assert money.get_count() == 1

    def test_setitem_update_count(self) -> None:
        money = Money(5)
        money[0] = {"100 рублей": 2}
        assert money.get_count() == 1

        money[0] = {}
        assert money.get_count() == 0

    def test_setitem_invalid_index(self) -> None:
        money = Money(5)
        with pytest.raises(IndexError, match="Индекс вне диапазона"):
            money[10] = {"100 рублей": 2}

    def test_string_representation(self) -> None:
        initial_data = [{"10 рублей": 5}, {"50 рублей": 3}]
        money = Money(3, initial_data)
        representation = str(money)
        assert "10 рублей" in representation
        assert "50 рублей" in representation
        assert "Пусто" in representation

    def test_count_updates_correctly(self) -> None:
        money = Money(5)
        assert money.get_count() == 0

        money[0] = {"10 рублей": 1}
        assert money.get_count() == 1

        money[1] = {"50 рублей": 2}
        assert money.get_count() == 2

        money[0] = {}
        assert money.get_count() == 1

        money[1] = {}
        assert money.get_count() == 0

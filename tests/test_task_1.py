#!/usr/bin/env python3

import pytest

from tasks.pair_class import Pair, make_pair


class TestPair:
    def test_creation_valid(self) -> None:
        pair = Pair(1, 5)
        assert pair.first == 1
        assert pair.second == 5

    def test_creation_invalid(self) -> None:
        with pytest.raises(ValueError, match="first должен быть меньше second"):
            Pair(5, 1)

    def test_rangecheck_inside(self) -> None:
        pair = Pair(1, 5)
        assert pair.rangecheck(3) is True

    def test_rangecheck_outside(self) -> None:
        pair = Pair(1, 5)
        assert pair.rangecheck(7) is False

    def test_rangecheck_lower_bound(self) -> None:
        pair = Pair(1, 5)
        assert pair.rangecheck(1) is True

    def test_rangecheck_upper_bound(self) -> None:
        pair = Pair(1, 5)
        assert pair.rangecheck(5) is False

    def test_addition(self) -> None:
        p1 = Pair(1, 3)
        p2 = Pair(2, 4)
        result = p1 + p2
        assert result.first == 3
        assert result.second == 7

    def test_subtraction(self) -> None:
        p1 = Pair(5, 8)
        p2 = Pair(2, 3)
        result = p1 - p2
        assert result.first == 3
        assert result.second == 5

    def test_multiplication(self) -> None:
        p1 = Pair(2, 3)
        p2 = Pair(3, 4)
        result = p1 * p2
        assert result.first == 6
        assert result.second == 12

    def test_division(self) -> None:
        p1 = Pair(6, 12)
        p2 = Pair(2, 3)
        result = p1 / p2
        assert result.first == 3
        assert result.second == 4

    def test_division_by_zero(self) -> None:
        p1 = Pair(1, 2)
        p2 = Pair(0, 3)
        with pytest.raises(ValueError, match="деление на ноль"):
            _ = p1 / p2

    def test_equality(self) -> None:
        p1 = Pair(1, 5)
        p2 = Pair(1, 5)
        p3 = Pair(1, 6)
        assert p1 == p2
        assert p1 != p3

    def test_comparison(self) -> None:
        p1 = Pair(1, 5)  # length 4
        p2 = Pair(1, 10)  # length 9
        assert p1 < p2
        assert p2 > p1
        assert p1 <= p2
        assert p2 >= p1

    def test_contains_operator(self) -> None:
        pair = Pair(1, 5)
        assert 3 in pair
        assert 7 not in pair
        assert 1 in pair
        assert 5 not in pair

    def test_make_pair_function(self) -> None:
        pair = make_pair(2, 6)
        assert isinstance(pair, Pair)
        assert pair.first == 2
        assert pair.second == 6

    def test_string_representation(self) -> None:
        pair = Pair(1, 5)
        assert str(pair) == "[1, 5)"
        assert repr(pair) == "Pair(1, 5)"

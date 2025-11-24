#!/usr/bin/env python3

from typing import Dict, List, Optional

MAX_SIZE = 100


class Money:
    def __init__(
        self, size: int = MAX_SIZE, initial_data: Optional[List[Dict[str, int]]] = None
    ) -> None:
        if size > MAX_SIZE:
            raise ValueError(f"Размер не может превышать {MAX_SIZE}")

        self._size = size
        self._count = 0
        self._denominations: List[Dict[str, int]] = [{} for _ in range(size)]

        if initial_data:
            for i, item in enumerate(initial_data):
                if i < size:
                    self._denominations[i] = item
                    if item:
                        self._count += 1
                else:
                    break

    def size(self) -> int:
        return self._size

    def get_count(self) -> int:
        return self._count

    def __getitem__(self, index: int) -> Dict[str, int]:
        if 0 <= index < self._size:
            return self._denominations[index]
        raise IndexError("Индекс вне диапазона")

    def __setitem__(self, index: int, value: Dict[str, int]) -> None:
        if 0 <= index < self._size:
            old_value = self._denominations[index]
            self._denominations[index] = value

            if old_value and not value:
                self._count -= 1
            elif not old_value and value:
                self._count += 1
        else:
            raise IndexError("Индекс вне диапазона")

    def __str__(self) -> str:
        result = []
        for i, denomination in enumerate(self._denominations):
            if denomination:
                for nominal, quantity in denomination.items():
                    result.append(f"[{i}]: Номинал '{nominal}' - Количество {quantity}")
            else:
                result.append(f"[{i}]: Пусто")
        return "\n".join(result)

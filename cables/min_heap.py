"""Min-heap (мінімальна купа) на базі масиву, реалізована з нуля.

Купу тримаємо в масиві без вказівників. Для вузла з індексом i:
    батько        = (i - 1) // 2
    лівий нащадок  = 2 * i + 1
    правий нащадок = 2 * i + 2
"""

from __future__ import annotations

from typing import List, Optional


class MinHeap:
    """Min-heap на базі масиву: батько завжди не більший за дітей,
    тож у корені (індекс 0) лежить мінімум.
    """

    def __init__(self, items: Optional[List[int]] = None) -> None:
        self._data: List[int] = list(items) if items else []
        if self._data:
            self._heapify()

    def __len__(self) -> int:
        return len(self._data)

    def peek(self) -> int:
        """Мінімум без видалення."""
        if not self._data:
            raise IndexError("peek з порожньої купи")
        return self._data[0]

    def push(self, value: int) -> None:
        """Додати елемент: кладемо в кінець і піднімаємо вгору."""
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> int:
        """Зняти й повернути мінімум.

        На місце кореня ставимо останній елемент і опускаємо його вниз.
        """
        if not self._data:
            raise IndexError("pop з порожньої купи")
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return top

    def _heapify(self) -> None:
        """Перетворює довільний масив у купу: зсіюємо вузли знизу вгору."""
        for i in range(len(self._data) // 2 - 1, -1, -1):
            self._sift_down(i)

    def _sift_up(self, i: int) -> None:
        """Піднімає елемент на позиції i вгору, доки інваріант не виконається."""
        while i > 0:
            parent = (i - 1) // 2
            if self._data[i] < self._data[parent]:
                self._data[i], self._data[parent] = self._data[parent], self._data[i]
                i = parent
            else:
                break

    def _sift_down(self, i: int) -> None:
        """Опускає елемент на позиції i вниз, доки інваріант не виконається."""
        n = len(self._data)
        while True:
            left, right = 2 * i + 1, 2 * i + 2
            smallest = i
            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest == i:
                break
            self._data[i], self._data[smallest] = self._data[smallest], self._data[i]
            i = smallest
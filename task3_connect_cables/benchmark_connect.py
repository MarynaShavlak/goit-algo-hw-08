"""Завдання 3 (бонус): чому купа — правильний вибір структури.

Порівнюємо O(n log n) (купа) проти O(n²) (відсортований список зі
вставкою через bisect.insort). Різниця стає відчутною вже на кількох
тисячах елементів.

Запуск:

    python -m task3_connect_cables.benchmark_connect
"""

from __future__ import annotations

import bisect
import random
import time

from cables import minimize_connection_cost, minimize_with_custom_heap


def minimize_with_sorted_list(cable_lengths: list) -> int:
    """Альтернатива O(n²): відсортований список, вставка через bisect."""
    if len(cable_lengths) <= 1:
        return 0
    arr = sorted(cable_lengths)
    total_cost = 0
    while len(arr) > 1:
        a = arr.pop(0)
        b = arr.pop(0)
        merged = a + b
        total_cost += merged
        bisect.insort(arr, merged)
    return total_cost


def _measure(func, data) -> float:
    """Час одного виклику func(data) у мілісекундах."""
    t = time.perf_counter()
    func(data)
    return (time.perf_counter() - t) * 1000


def main() -> None:
    random.seed(42)

    for _ in range(50):
        data = [random.randint(1, 1000) for _ in range(random.randint(0, 50))]
        assert (minimize_with_sorted_list(data)
                == minimize_connection_cost(data)
                == minimize_with_custom_heap(data))
    print("Усі три реалізації дають однакові результати\n")

    sizes = [500, 1000, 2000, 4000, 8000]
    header = f"{'n':>7} | {'heapq, мс':>11} | {'MinHeap, мс':>12} | {'sorted, мс':>11}"
    print(header)
    print("-" * len(header))

    for n in sizes:
        data = [random.randint(1, 100_000) for _ in range(n)]
        t_heap = _measure(minimize_connection_cost, data)
        t_custom = _measure(minimize_with_custom_heap, data)
        t_sort = _measure(minimize_with_sorted_list, data)
        print(f"{n:>7} | {t_heap:>11.2f} | {t_custom:>12.2f} | {t_sort:>11.2f}")

    print("\nВисновок: купа (heapq і власний MinHeap) масштабується як "
          "O(n log n),\nа sorted-list — як O(n²): його час росте значно "
          "швидше зі збільшенням n.")


if __name__ == "__main__":
    main()
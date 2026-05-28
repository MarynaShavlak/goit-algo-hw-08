"""Завдання 3: мінімальна вартість об'єднання кабелів через купу.

Кабелі об'єднують по два; вартість з'єднання = сумі довжин, а загальна
вартість = сума всіх з'єднань. Жадібно щоразу беремо два найкоротші
кабелі: їхня довжина ще багато разів увійде в наступні суми, тому її
краще "погасити" якомога раніше (той самий принцип, що в коді Хаффмана).
"""

from __future__ import annotations

import heapq
from typing import Any, Dict, List, Tuple

from cables.min_heap import MinHeap


def minimize_connection_cost(cable_lengths: List[int]) -> int:
    """Мінімальна вартість об'єднання всіх кабелів (на стандартному heapq)."""
    if len(cable_lengths) <= 1:
        return 0

    heap = list(cable_lengths)  # копія, щоб не мутувати вхід
    heapq.heapify(heap)

    total_cost = 0
    while len(heap) > 1:
        shortest = heapq.heappop(heap)
        second_shortest = heapq.heappop(heap)
        merged = shortest + second_shortest
        total_cost += merged
        heapq.heappush(heap, merged)

    return total_cost


def minimize_with_custom_heap(cable_lengths: List[int]) -> int:
    """Те саме, але на власному класі MinHeap (без heapq)."""
    if len(cable_lengths) <= 1:
        return 0
    heap = MinHeap(cable_lengths)
    total_cost = 0
    while len(heap) > 1:
        a = heap.pop()
        b = heap.pop()
        merged = a + b
        total_cost += merged
        heap.push(merged)
    return total_cost


def minimize_with_history(
        cable_lengths: List[int],
) -> Tuple[int, List[Dict[str, Any]]]:
    """Виконує алгоритм і повертає (вартість, історія_кроків) для демонстрації.

    Кожен запис містить:
      'step'        — номер кроку (0 = початковий стан),
      'heap_sorted' — стан купи у вигляді відсортованого списку,
      'heap_array'  — фактичний масив купи (для дерева),
      'picked'      — які два значення витягли (None для step=0),
      'merged'      — їхня сума, що пішла назад у купу,
      'total_cost'  — накопичена вартість.
    """
    history: List[Dict[str, Any]] = []
    if len(cable_lengths) <= 1:
        return 0, history

    heap = list(cable_lengths)
    heapq.heapify(heap)
    history.append({
        "step": 0, "heap_sorted": sorted(heap), "heap_array": heap.copy(),
        "picked": None, "merged": None, "total_cost": 0,
    })

    total_cost, step = 0, 1
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        merged = a + b
        total_cost += merged
        heapq.heappush(heap, merged)
        history.append({
            "step": step, "heap_sorted": sorted(heap), "heap_array": heap.copy(),
            "picked": (a, b), "merged": merged, "total_cost": total_cost,
        })
        step += 1

    return total_cost, history
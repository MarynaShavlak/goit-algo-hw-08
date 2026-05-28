"""Тести для Завдання 3 (мінімізація вартості з'єднання кабелів)."""

from cables import (
    MinHeap,
    minimize_connection_cost,
    minimize_with_custom_heap,
)


def test_basic_cases():
    assert minimize_connection_cost([]) == 0
    assert minimize_connection_cost([7]) == 0
    assert minimize_connection_cost([3, 5]) == 8


def test_known_examples():
    assert minimize_connection_cost([4, 3, 2, 6]) == 29
    assert minimize_connection_cost([1, 2, 10, 45, 12, 3, 14]) == 180


def test_duplicates():
    assert minimize_connection_cost([5, 5, 5, 5]) == 40
    assert minimize_connection_cost([1] * 8) == 24


def test_input_not_mutated():
    src = [4, 3, 2, 6]
    minimize_connection_cost(src)
    assert src == [4, 3, 2, 6]


def test_two_implementations_agree():
    for case in [[1, 2, 10, 45, 12, 3, 14], [5, 5, 5, 5], [1] * 8, [100, 1]]:
        assert minimize_connection_cost(case) == minimize_with_custom_heap(case)


def test_minheap_basic():
    h = MinHeap([5, 3, 8, 1, 9, 2])
    assert h.peek() == 1
    assert len(h) == 6
    out = [h.pop() for _ in range(6)]
    assert out == [1, 2, 3, 5, 8, 9]
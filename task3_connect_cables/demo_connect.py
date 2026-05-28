"""Завдання 3: демонстрація мінімізації вартості з'єднання кабелів.

Показує покрокову роботу жадібного алгоритму на базі купи трьома способами:
  1. Стовпчики      — стан купи як відсортована множина значень.
  2. Дерево купи    — фактична структура купи в масиві після кожного кроку.
  3. Дерево об'єднань (Хаффман-стиль) — як склалася підсумкова вартість.

Запуск з кореня репозиторію:

    python -m task3_connect_cables.demo_connect
"""

from __future__ import annotations

import heapq
import math
from typing import Dict, Optional, Tuple

import matplotlib.pyplot as plt

from cables import minimize_connection_cost, minimize_with_history

KEYS_DEMO = [4, 3, 2, 6]
BIG_DEMO = [1, 2, 10, 45, 12, 3, 14]

COLOR_MERGED = "#4CAF50"   # щойно об'єднаний кабель
COLOR_NORMAL = "#64B5F6"   # решта
COLOR_LEAF = "#FFD54F"     # листя дерева об'єднань (початкові кабелі)


def _print_history(cable_lengths: list) -> int:
    """Друкує покроковий журнал роботи алгоритму (текст)."""
    cost, history = minimize_with_history(cable_lengths)
    print(f"Кабелі: {cable_lengths}")
    for h in history:
        if h["step"] == 0:
            print(f"  Крок 0 — початкова купа: {h['heap_sorted']}")
        else:
            a, b = h["picked"]
            print(f"  Крок {h['step']}: взяли {a} та {b} → з'єднали в "
                  f"{h['merged']} | купа: {h['heap_sorted']} | "
                  f"вартість: {h['total_cost']}")
    print(f"  Підсумкова вартість: {cost}\n")
    return cost


# Спосіб 1: стовпчики (купа як відсортований набір)

def visualize_steps_bars(cable_lengths: list, title_suffix: str = "") -> int:
    """Малює кожен крок як горизонтальні стовпчики."""
    cost, history = minimize_with_history(cable_lengths)
    n_steps = len(history)

    fig, axes = plt.subplots(n_steps, 1, figsize=(11, 2.0 * n_steps),
                             constrained_layout=True)
    if n_steps == 1:
        axes = [axes]

    max_val = max(max(h["heap_sorted"]) if h["heap_sorted"] else 0
                  for h in history)

    for ax, h in zip(axes, history):
        state, picked, merged = h["heap_sorted"], h["picked"], h["merged"]
        colors = [COLOR_MERGED if (merged is not None and v == merged)
                  else COLOR_NORMAL for v in state]
        bars = ax.barh(range(len(state)), state, color=colors,
                       edgecolor="black", height=0.6)
        for bar, val in zip(bars, state):
            ax.text(val + max_val * 0.015, bar.get_y() + bar.get_height() / 2,
                    str(val), va="center", fontsize=10, fontweight="bold")

        if h["step"] == 0:
            title = f"Крок 0 — початкова купа: {state}"
        else:
            a, b = picked
            title = (f"Крок {h['step']}: взяли {a} та {b}  →  з'єднали в "
                     f"{merged}   |   накопичена вартість: {h['total_cost']}")
        ax.set_title(title, fontsize=11, loc="left")
        ax.set_xlim(0, max_val * 1.2)
        ax.set_yticks([])
        ax.set_xlabel("Довжина")
        ax.grid(axis="x", alpha=0.3)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.suptitle(f"Спосіб 1 — стовпчики{title_suffix}\n"
                 f"Підсумкова вартість: {cost}",
                 fontsize=13, fontweight="bold")
    plt.show()
    return cost


# Спосіб 2: купа як бінарне дерево на кожному кроці

def _node_positions(n: int) -> Dict[int, Tuple[float, float]]:
    """Координати вузлів повного бінарного дерева розміру n."""
    if n == 0:
        return {}
    max_level = int(math.log2(n))
    positions = {}
    for i in range(n):
        level = int(math.log2(i + 1))
        pos_in_level = i - (2 ** level - 1)
        span = 2 ** (max_level - level)
        nodes_at_max = max(1, 2 ** max_level)
        x = (pos_in_level * span + span / 2) / nodes_at_max
        positions[i] = (x, -float(level))
    return positions


def _draw_heap_tree(ax, heap_array: list, new_value: Optional[int],
                    title: str) -> None:
    """Малює одну купу як дерево на заданій осі."""
    if not heap_array:
        ax.text(0.5, 0.5, "(купа порожня)", ha="center", va="center",
                transform=ax.transAxes, fontsize=12)
        ax.set_title(title, fontsize=10, loc="left")
        ax.axis("off")
        return

    n = len(heap_array)
    positions = _node_positions(n)
    max_level = int(math.log2(n))

    for i in range(n):
        for child in (2 * i + 1, 2 * i + 2):
            if child < n:
                x1, y1 = positions[i]
                x2, y2 = positions[child]
                ax.plot([x1, x2], [y1, y2], "k-", lw=1, zorder=1)

    xs, ys, colors = [], [], []
    for i, val in enumerate(heap_array):
        x, y = positions[i]
        is_new = (new_value is not None and val == new_value
                  and heap_array.count(val) == 1)
        xs.append(x); ys.append(y)
        colors.append(COLOR_MERGED if is_new else COLOR_NORMAL)
    ax.scatter(xs, ys, s=700, c=colors, edgecolors="black",
               linewidths=1.5, zorder=2)
    for i, val in enumerate(heap_array):
        x, y = positions[i]
        ax.text(x, y, str(val), ha="center", va="center",
                fontsize=10, fontweight="bold", zorder=3)

    ax.set_xlim(-0.15, 1.15)
    ax.set_ylim(-max_level - 0.6, 0.4)
    ax.axis("off")
    ax.set_title(title, fontsize=10, loc="left")


def visualize_steps_heap_tree(cable_lengths: list, title_suffix: str = "") -> int:
    """Малює стан КУПИ як бінарне дерево на кожному кроці."""
    cost, history = minimize_with_history(cable_lengths)
    n_steps = len(history)

    fig, axes = plt.subplots(n_steps, 1, figsize=(10, 2.4 * n_steps),
                             constrained_layout=True)
    if n_steps == 1:
        axes = [axes]

    for ax, h in zip(axes, history):
        if h["step"] == 0:
            title = f"Крок 0 — купа після heapify: {h['heap_array']}"
        else:
            a, b = h["picked"]
            title = (f"Крок {h['step']}: pop({a}), pop({b}), push({h['merged']})"
                     f"   |   купа: {h['heap_array']}   |   "
                     f"вартість: {h['total_cost']}")
        _draw_heap_tree(ax, h["heap_array"], h["merged"], title)

    fig.suptitle(f"Спосіб 2 — купа як бінарне дерево{title_suffix}\n"
                 f"Підсумкова вартість: {cost}",
                 fontsize=13, fontweight="bold")
    plt.show()
    return cost


# Спосіб 3: дерево об'єднань (Хаффман-стиль)

class _Cable:
    """Вузол дерева об'єднань: довжина + посилання на дочірні кабелі."""
    _counter = 0

    def __init__(self, length, left=None, right=None):
        self.length = length
        self.left = left
        self.right = right
        self.id = _Cable._counter
        _Cable._counter += 1

    def __lt__(self, other):
        return (self.length, self.id) < (other.length, other.id)


def _build_merge_tree(cable_lengths: list) -> Optional[_Cable]:
    """Будує дерево об'єднань тим самим жадібним алгоритмом."""
    _Cable._counter = 0
    if not cable_lengths:
        return None
    heap = [_Cable(x) for x in cable_lengths]
    heapq.heapify(heap)
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, _Cable(a.length + b.length, left=a, right=b))
    return heap[0]


def _draw_merge_tree(root: Optional[_Cable], title: str) -> None:
    """Малює дерево об'єднань: листя жовті, внутрішні вузли блакитні."""
    if root is None:
        print("Порожнє дерево")
        return

    positions = {}
    leaf_counter = [0]

    def assign(node, depth=0):
        if node.left is None and node.right is None:
            x = float(leaf_counter[0])
            leaf_counter[0] += 1
            positions[node.id] = (x, -float(depth), node)
            return x
        xl = assign(node.left, depth + 1)
        xr = assign(node.right, depth + 1)
        x = (xl + xr) / 2
        positions[node.id] = (x, -float(depth), node)
        return x

    assign(root)
    fig, ax = plt.subplots(figsize=(11, 6), constrained_layout=True)

    def draw_edges(node):
        x, y, _ = positions[node.id]
        for child in (node.left, node.right):
            if child is not None:
                cx, cy, _ = positions[child.id]
                ax.plot([x, cx], [y, cy], "k-", lw=1, zorder=1)
                draw_edges(child)

    draw_edges(root)
    for x, y, node in positions.values():
        is_leaf = node.left is None and node.right is None
        ax.scatter([x], [y], s=900, c=COLOR_LEAF if is_leaf else COLOR_NORMAL,
                   edgecolors="black", linewidths=1.5, zorder=2)
        ax.text(x, y, str(node.length), ha="center", va="center",
                fontsize=10, fontweight="bold", zorder=3)

    ax.set_title(title, fontsize=13)
    ax.axis("off")
    plt.show()


def main() -> None:
    print("=" * 60)
    print("МІНІМІЗАЦІЯ ВАРТОСТІ З'ЄДНАННЯ КАБЕЛІВ (купа / min-heap)")
    print("=" * 60)

    _print_history(KEYS_DEMO)
    _print_history(BIG_DEMO)

    print(f"Перевірка minimize_connection_cost({KEYS_DEMO}) = "
          f"{minimize_connection_cost(KEYS_DEMO)}")
    print(f"Перевірка minimize_connection_cost({BIG_DEMO}) = "
          f"{minimize_connection_cost(BIG_DEMO)}\n")

    # Три способи візуалізації для невеликого прикладу
    visualize_steps_bars(KEYS_DEMO, title_suffix=f" для {KEYS_DEMO}")
    visualize_steps_heap_tree(KEYS_DEMO, title_suffix=f" для {KEYS_DEMO}")
    _draw_merge_tree(_build_merge_tree(KEYS_DEMO),
                     f"Спосіб 3 — дерево об'єднань для {KEYS_DEMO}")

    # Дерево об'єднань для більшого прикладу
    _draw_merge_tree(_build_merge_tree(BIG_DEMO),
                     f"Спосіб 3 — дерево об'єднань для {BIG_DEMO}")


if __name__ == "__main__":
    main()
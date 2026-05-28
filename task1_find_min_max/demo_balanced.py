"""
Завдання 1. Пошук мінімуму і максимуму в BST та AVL.

Будуємо обидва дерева з набору [50, 30, 70, 20, 40, 60, 90, 10, 25, 80],
шукаємо найменше і найбільше значення (ітеративно та рекурсивно) і малюємо
шлях, яким іде алгоритм.

Тут ключі вставляються вдало, тому AVL не робить жодного обертання і виходить
таким самим, як BST. Випадок з обертаннями — у demo_worst_case.py.

Запуск з кореня репозиторію:

    python -m task1_find_min_max.demo_balanced
"""

from __future__ import annotations

import matplotlib.pyplot as plt

from trees import AVL, BST, draw_tree

KEYS_DEMO = [50, 30, 70, 20, 40, 60, 90, 10, 25, 80]


def _header(title: str) -> None:
    """Друкує заголовок секції в рамці з символів '='."""
    print("=" * 60)
    print(title)
    print("=" * 60)


def _print_steps(steps: list) -> None:
    """Друкує журнал кроків алгоритму пошуку."""
    print(f"\nУсього кроків: {len(steps)}\n")
    for i, s in enumerate(steps, 1):
        print(f"Крок {i}. Поточний вузол: {s['current']:>2}")
        print(f"         Шлях:           {' → '.join(map(str, s['path']))}")
        print(f"         Дія:            {s['action']}")
        print()


def _print_path(label: str, value, path: list) -> None:
    """Друкує шлях від кореня до знайденого вузла і кількість кроків."""
    route = " → ".join(map(str, path))
    print(f"Шлях до {label} ({value}): {route} — {len(path) - 1} кроків")


def _draw_steps(tree, steps: list, title: str) -> None:
    """Малює стан дерева на кожному кроці; пройдений шлях підсвічено."""
    fig, axes = plt.subplots(1, len(steps), figsize=(5.5 * len(steps), 5),
                             constrained_layout=True)
    if len(steps) == 1:
        axes = [axes]
    for ax, step in zip(axes, steps):
        marker = "✓ STOP" if step["done"] else "→ далі"
        ax_title = f"Крок: вузол {step['current']}  ({marker})"
        draw_tree(ax, tree.root, ax_title, path_keys=step["path"])
    fig.suptitle(title, fontsize=13)
    plt.show()


def _demo_tree(tree, name: str) -> None:
    """Спільний сценарій демонстрації для будь-якого дерева (BST або AVL).

    Вставляє ключі, друкує мінімум і максимум обома способами, а потім
    показує покроковий пошук — і друком, і візуалізацією.
    """
    _header(name)
    for k in KEYS_DEMO:
        tree.insert(k)

    print(f"\nВставлені ключі: {KEYS_DEMO}")
    print(f"Мінімум (ітеративно): {tree.find_min()}")
    print(f"Мінімум (рекурсивно): {tree.find_min_rec()}")
    print(f"Максимум (ітеративно): {tree.find_max()}")
    print(f"Максимум (рекурсивно): {tree.find_max_rec()}")

    mn, path_min = tree.find_min_with_path()
    mx, path_max = tree.find_max_with_path()
    print()
    _print_path("мінімуму", mn, path_min)
    _print_path("максимуму", mx, path_max)

    # Покроковий пошук мінімуму: рахуємо кроки один раз і перевикористовуємо
    min_steps = tree.find_min_steps()
    print(f"\n--- Покроковий пошук МІНІМУМУ в {name} ---")
    _print_steps(min_steps)
    _draw_steps(tree, min_steps, f"Покроковий пошук мінімуму в {name}")

    # Покроковий пошук максимуму
    max_steps = tree.find_max_steps()
    print(f"\n--- Покроковий пошук МАКСИМУМУ в {name} ---")
    _print_steps(max_steps)
    _draw_steps(tree, max_steps, f"Покроковий пошук максимуму в {name}")


def main() -> None:
    _demo_tree(BST(verbose=True), "BST")
    print()
    _demo_tree(AVL(verbose=True), "AVL")


if __name__ == "__main__":
    main()
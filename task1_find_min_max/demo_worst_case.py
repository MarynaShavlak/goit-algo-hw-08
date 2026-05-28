"""Завдання 1: де BST і AVL принципово різні — найгірший випадок.

Подаємо ключі у відсортованому порядку 1, 2, …, 15 (для пошуку максимуму)
і у спадному 15, 14, …, 1 (для пошуку мінімуму).

* У BST без балансування дерево вироджується в однозв'язний список висотою n.
* В AVL завдяки обертанням висота лишається ≈ log₂ n.

Журнал AVL із verbose=True друкує кожне обертання — на відсортованому вводі
їх багато, і це добре видно.

Запуск:

    python -m task1_find_min_max.demo_worst_case
"""

from __future__ import annotations

import matplotlib.pyplot as plt

from trees import AVL, BST, draw_tree


def _header(title: str) -> None:
    """Друкує заголовок секції в рамці з символів '='."""
    print("=" * 70)
    print(title)
    print("=" * 70)


def _demo_worst_case(keys: list, mode: str) -> None:
    """Демонструє виродження BST проти збалансованості AVL на поганому вводі.

    mode = 'max' — зростаючий ввід, дерево вироджується праворуч;
    mode = 'min' — спадний ввід, дерево вироджується ліворуч.
    """
    ascending = keys[0] < keys[-1]
    side = "праву" if ascending else "ліву"
    order_noun = "зростаючому" if ascending else "спадному"
    order_adj = "Зростаючий" if ascending else "Спадний"

    _header(f"FIND_{mode.upper()} на {order_noun} вводі: {keys}")

    print("\nБудуємо BST (без verbose — для BST тут немає що показувати):")
    bst = BST(verbose=False)
    for k in keys:
        bst.insert(k)
    print(f"BST побудовано — вироджений у {side} гілку.")

    print("\nБудуємо AVL (verbose=True — побачимо обертання):")
    avl = AVL(verbose=True)
    for k in keys:
        avl.insert(k)

    # Назва методу збирається з mode: find_max_with_path / find_min_with_path
    method = f"find_{mode}_with_path"
    val_bst, path_bst = getattr(bst, method)()
    val_avl, path_avl = getattr(avl, method)()
    bst_steps = len(path_bst) - 1
    avl_steps = len(path_avl) - 1

    print(f"\nBST: {mode} = {val_bst}, кроків: {bst_steps}")
    print(f"AVL: {mode} = {val_avl}, кроків: {avl_steps}")
    print(f"Виграш AVL: у {bst_steps / max(1, avl_steps):.1f} раз(и)")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6), constrained_layout=True)
    draw_tree(
        axes[0], bst.root,
        f"BST вироджений | {mode} = {val_bst}, кроків: {bst_steps}",
        path_keys=path_bst,
    )
    draw_tree(
        axes[1], avl.root,
        f"AVL збалансоване | {mode} = {val_avl}, кроків: {avl_steps}",
        path_keys=path_avl,
    )
    fig.suptitle(
        f"{order_adj} ввід — найгірший випадок для BST (find_{mode})",
        fontsize=12,
    )
    plt.show()


def main() -> None:
    _demo_worst_case(list(range(1, 16)), "max")     # 1, 2, …, 15
    _demo_worst_case(list(range(15, 0, -1)), "min")  # 15, 14, …, 1


if __name__ == "__main__":
    main()
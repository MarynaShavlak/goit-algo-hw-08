"""Завдання 2: сума всіх значень у BST та AVL.

Будуємо обидва дерева з [50, 30, 70, 20, 40, 60, 90, 10, 25, 80],
обчислюємо суму трьома способами:

* tree_sum — рекурсивна (стек глибини O(h));
* tree_sum_iter — ітеративна (явний стек, безпечна для глибоких дерев);
* sum(keys) — еталон для звірки.

Малюємо дерево з підсвіченими всіма вузлами — щоб показати, що tree_sum
обходить кожен з них (на відміну від find_max, який відвідує лише праву гілку).

Запуск:

    python -m task2_tree_sum.demo_sum
"""

from __future__ import annotations

import matplotlib.pyplot as plt

from trees import AVL, BST, collect_all_keys, draw_tree

KEYS_DEMO = [50, 30, 70, 20, 40, 60, 90, 10, 25, 80]


def main() -> None:
    print("Вставлені ключі:", KEYS_DEMO)
    print("Очікувана сума (sum() з Python):", sum(KEYS_DEMO))

    bst = BST(verbose=True)
    for k in KEYS_DEMO:
        bst.insert(k)
    bst_sum = bst.tree_sum()
    print(f"\nBST: сума (рекурсивна):  {bst_sum}")
    print(f"BST: сума (ітеративна):  {bst.tree_sum_iter()}")

    avl = AVL(verbose=False)
    for k in KEYS_DEMO:
        avl.insert(k)
    avl_sum = avl.tree_sum()
    print(f"AVL: сума (рекурсивна):  {avl_sum}")
    print(f"AVL: сума (ітеративна):  {avl.tree_sum_iter()}")
    print(f"Збіг BST/AVL: {bst_sum == avl_sum}")

    # Візуалізація: усі вузли в BST підсвічені — показує, що обхід повний
    all_keys = collect_all_keys(bst.root)
    print(f"\nУсього вузлів: {len(all_keys)}")
    print(f"Усі вузли (preorder): {all_keys}")
    print(f"Їх сума: {sum(all_keys)}")

    fig, ax = plt.subplots(figsize=(9, 6), constrained_layout=True)
    draw_tree(
        ax, bst.root,
        f"BST: tree_sum відвідує ВСІ {len(all_keys)} вузли. Сума = {bst_sum}",
        path_keys=all_keys,
    )
    plt.show()


if __name__ == "__main__":
    main()
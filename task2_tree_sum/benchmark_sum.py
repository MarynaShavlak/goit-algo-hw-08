"""Завдання 2 (бонус): емпірична перевірка, що сума по дереву — це O(n).

На відміну від find_max / find_min, де AVL гарантує O(log n) і виграє на
поганих даних, тут обидві структури мусять обійти всі n вузлів. Тож:

* час обчислення суми має зростати лінійно з n;
* BST і AVL мають показувати близькі часи (баланс на суму не впливає).

Щоб це побачити, заміряємо не один розмір, а кілька — і дивимось на час
у розрахунку на один вузол: для O(n) він має лишатися приблизно сталим.

Запуск:

    python -m task2_tree_sum.benchmark_sum
"""

from __future__ import annotations

import random
import time

from trees import AVL, BST

SIZES = [1000, 2000, 4000, 8000]  # подвоюємо n, щоб побачити подвоєння часу
RUNS = 20                          # усереднення на кожному розмірі


def _build(tree_cls, keys: list):
    """Створює дерево потрібного типу і вставляє всі ключі."""
    tree = tree_cls()
    for k in keys:
        tree.insert(k)
    return tree


def _measure(func, runs: int) -> float:
    """Повертає НАЙКРАЩИЙ (мінімальний) час виклику func у мілісекундах.

    Мінімум надійніший за середнє: випадковий шум від ОС тільки збільшує
    час, тож найменший вимір найближчий до «чистого» часу обчислення.
    Перший виклик — прогрів (кеш), його не враховуємо.
    """
    func()  # warm-up
    best = float("inf")
    for _ in range(runs):
        t0 = time.perf_counter()
        func()
        best = min(best, time.perf_counter() - t0)
    return best * 1000


def main() -> None:
    random.seed(42)

    print(f"Усереднення: найкращий час із {RUNS} запусків на кожен розмір\n")
    header = f"{'n':>7} | {'BST, мс':>9} | {'AVL, мс':>9} | {'BST нс/вузол':>13} | {'суми збігаються':>16}"
    print(header)
    print("-" * len(header))

    for n in SIZES:
        keys = random.sample(range(1, n * 10), n)
        bst = _build(BST, keys)
        avl = _build(AVL, keys)

        t_bst = _measure(bst.tree_sum, RUNS)
        t_avl = _measure(avl.tree_sum, RUNS)
        ns_per_node = t_bst * 1_000_000 / n  # мс → нс, поділене на кількість вузлів
        same = bst.tree_sum() == avl.tree_sum()

        print(f"{n:>7} | {t_bst:>9.3f} | {t_avl:>9.3f} | {ns_per_node:>13.1f} | {str(same):>16}")

    print(
        "\nВисновок:\n"
        "• час BST і AVL на кожному розмірі майже однаковий — баланс не "
        "впливає на суму;\n"
        "• колонка «нс/вузол» лишається приблизно сталою — це і є ознака "
        "лінійної складності O(n): час росте пропорційно кількості вузлів."
    )


if __name__ == "__main__":
    main()
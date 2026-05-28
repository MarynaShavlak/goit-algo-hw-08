"""Зберігає картинки трьох способів візуалізації Завдання 3 у assets/.

Запуск з кореня репозиторію (графіки НЕ відкриваються у вікнах, а
зберігаються у файли):

    python -m task3_connect_cables.save_figures
"""

from __future__ import annotations

import os

import matplotlib
matplotlib.use("Agg")  # без вікон — лише збереження у файл
import matplotlib.pyplot as plt

from task3_connect_cables import demo_connect as d

ASSETS = "assets"
KEYS = d.KEYS_DEMO   # [4, 3, 2, 6]
BIG = d.BIG_DEMO     # [1, 2, 10, 45, 12, 3, 14]

_targets = [
    "cable_sposib1_bars.png",
    "cable_sposib2_heap_tree.png",
    "cable_sposib3_merge_tree.png",
    "cable_sposib3_merge_tree_big.png",
]
_index = [0]


def _save_instead_of_show() -> None:
    """Підміна plt.show: зберігає поточну фігуру у файл і закриває її."""
    if _index[0] < len(_targets):
        path = os.path.join(ASSETS, _targets[_index[0]])
        plt.savefig(path, dpi=110, bbox_inches="tight")
        print(f"Збережено: {path}")
    _index[0] += 1
    plt.close()


def main() -> None:
    os.makedirs(ASSETS, exist_ok=True)
    d.plt.show = _save_instead_of_show  # перехоплюємо show у демо

    d.visualize_steps_bars(KEYS, title_suffix=f" для {KEYS}")
    d.visualize_steps_heap_tree(KEYS, title_suffix=f" для {KEYS}")
    d._draw_merge_tree(d._build_merge_tree(KEYS),
                       f"Спосіб 3 — дерево об'єднань для {KEYS}")
    d._draw_merge_tree(d._build_merge_tree(BIG),
                       f"Спосіб 3 — дерево об'єднань для {BIG}")

    print("\nГотово. Усі картинки — у папці assets/")


if __name__ == "__main__":
    main()

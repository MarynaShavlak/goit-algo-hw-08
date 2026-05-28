"""Спільні утиліти візуалізації для BST і AVL.

Дві базові функції — обчислення координат вузлів і малювання дерева
через :mod:`networkx`. Червоним підсвічуються вузли і ребра, що
належать шляху ``path_keys`` (наприклад, шлях алгоритму ``find_max``).
"""

from __future__ import annotations

from typing import Iterable, List, Optional, Tuple

import networkx as nx

# Кольори і розміри елементів — зібрані тут, щоб легко змінювати вигляд
COLOR_PATH_NODE = "#e74c3c"    # вузол на шляху алгоритму
COLOR_PLAIN_NODE = "#3498db"   # звичайний вузол
COLOR_PATH_EDGE = "#c0392b"    # ребро на шляху
COLOR_PLAIN_EDGE = "#bdc3c7"   # звичайне ребро
NODE_SIZE = 520
PATH_EDGE_WIDTH = 2.5
PLAIN_EDGE_WIDTH = 1.0


def collect_positions(
        node,
        x: float = 0.0,
        y: float = 0.0,
        dx: float = 1.0,
        pos: Optional[dict] = None,
        edges: Optional[list] = None,
        parent=None,
) -> Tuple[dict, list]:
    """Рекурсивно обчислює координати вузлів для красивого малювання.

    Дерево розкладається так, щоб ліві піддерева опинялись зліва, праві —
    справа, з геометричним зменшенням горизонтального кроку (``dx /= 2``
    на кожному рівні).
    """
    if pos is None:
        pos = {}
        edges = []
    if node is None:
        return pos, edges
    pos[node.key] = (x, y)
    if parent is not None:
        edges.append((parent, node.key))
    collect_positions(node.left, x - dx, y - 1, dx / 2, pos, edges, node.key)
    collect_positions(node.right, x + dx, y - 1, dx / 2, pos, edges, node.key)
    return pos, edges


def draw_tree(
        ax,
        root,
        title: str,
        path_keys: Optional[Iterable[int]] = None,
) -> None:
    """Малює дерево; вузли і ребра шляху — червоні, решта — сірі."""
    if root is None:
        ax.set_title(title + " (порожнє)")
        ax.axis("off")
        return

    pos, edges = collect_positions(root)
    G = nx.DiGraph()
    G.add_nodes_from(pos.keys())
    G.add_edges_from(edges)

    # Матеріалізуємо шлях ОДИН раз — безпечно і для списків, і для генераторів
    keys_list = list(path_keys or [])
    path_set = set(keys_list)
    path_edges = {
        (a, b) for a, b in zip(keys_list, keys_list[1:])
    }

    edge_colors = [
        COLOR_PATH_EDGE if (u, v) in path_edges else COLOR_PLAIN_EDGE
        for u, v in G.edges()
    ]
    edge_widths = [
        PATH_EDGE_WIDTH if (u, v) in path_edges else PLAIN_EDGE_WIDTH
        for u, v in G.edges()
    ]
    node_colors = [
        COLOR_PATH_NODE if n in path_set else COLOR_PLAIN_NODE
        for n in G.nodes()
    ]

    nx.draw_networkx_edges(
        G, pos, edge_color=edge_colors, width=edge_widths, ax=ax, arrows=False
    )
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=NODE_SIZE, ax=ax)
    nx.draw_networkx_labels(
        G, pos, font_size=8, font_color="white", font_weight="bold", ax=ax
    )
    ax.set_title(title)
    ax.axis("off")


def collect_all_keys(node, keys: Optional[List[int]] = None) -> List[int]:
    """Збирає всі ключі дерева в preorder-порядку."""
    if keys is None:
        keys = []
    if node is not None:
        keys.append(node.key)
        collect_all_keys(node.left, keys)
        collect_all_keys(node.right, keys)
    return keys
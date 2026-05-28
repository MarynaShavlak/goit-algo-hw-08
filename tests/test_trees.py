"""Тести для Завдань 1-2: find_min / find_max і tree_sum у BST та AVL.

Перевіряють, що алгоритми пошуку й суми коректні для обох структур на
збалансованих і вироджених даних, правильно обробляють граничні випадки
(порожнє дерево, один вузол, дублікати), а AVL зберігає інваріант балансу.
"""

import pytest

from trees import AVL, BST

BALANCED_KEYS = [50, 30, 70, 20, 40, 60, 90, 10, 25, 80]
ASCENDING = list(range(1, 16))       # 1..15 — найгірший випадок для find_max у BST
DESCENDING = list(range(15, 0, -1))  # 15..1 — найгірший випадок для find_min у BST

ALL_SHAPES = [BALANCED_KEYS, ASCENDING, DESCENDING]


def _build(tree_cls, keys):
    tree = tree_cls()
    for k in keys:
        tree.insert(k)
    return tree


# --- Завдання 1: find_min / find_max ---

@pytest.mark.parametrize("tree_cls", [BST, AVL])
@pytest.mark.parametrize("keys", ALL_SHAPES)
def test_find_min_max(tree_cls, keys):
    tree = _build(tree_cls, keys)
    assert tree.find_min() == min(keys)
    assert tree.find_max() == max(keys)


@pytest.mark.parametrize("tree_cls", [BST, AVL])
@pytest.mark.parametrize("keys", ALL_SHAPES)
def test_iterative_matches_recursive(tree_cls, keys):
    tree = _build(tree_cls, keys)
    assert tree.find_min() == tree.find_min_rec()
    assert tree.find_max() == tree.find_max_rec()


@pytest.mark.parametrize("tree_cls", [BST, AVL])
def test_single_node(tree_cls):
    tree = _build(tree_cls, [42])
    assert tree.find_min() == tree.find_max() == 42
    assert tree.tree_sum() == 42


@pytest.mark.parametrize("tree_cls", [BST, AVL])
def test_empty_tree_raises(tree_cls):
    tree = tree_cls()
    for method in ("find_min", "find_max", "find_min_rec", "find_max_rec"):
        with pytest.raises(ValueError):
            getattr(tree, method)()


@pytest.mark.parametrize("tree_cls", [BST, AVL])
def test_empty_path_is_safe(tree_cls):
    tree = tree_cls()
    assert tree.find_min_with_path() == (None, [])
    assert tree.find_max_with_path() == (None, [])


def test_known_paths_balanced():
    """Шлях до min/max на демо-даних — точно як у README."""
    bst = _build(BST, BALANCED_KEYS)
    assert bst.find_min_with_path() == (10, [50, 30, 20, 10])
    assert bst.find_max_with_path() == (90, [50, 70, 90])


# --- Завдання 2: tree_sum ---

@pytest.mark.parametrize("tree_cls", [BST, AVL])
@pytest.mark.parametrize("keys", ALL_SHAPES)
def test_tree_sum_matches_builtin(tree_cls, keys):
    tree = _build(tree_cls, keys)
    expected = sum(set(keys))  # дублікати при вставці ігноруються
    assert tree.tree_sum() == expected
    assert tree.tree_sum_iter() == expected


@pytest.mark.parametrize("tree_cls", [BST, AVL])
def test_tree_sum_empty(tree_cls):
    tree = tree_cls()
    assert tree.tree_sum() == 0
    assert tree.tree_sum_iter() == 0


@pytest.mark.parametrize("tree_cls", [BST, AVL])
def test_duplicates_ignored(tree_cls):
    tree = _build(tree_cls, [5, 5, 5, 3, 3, 8])
    assert tree.tree_sum() == 5 + 3 + 8
    assert tree.find_min() == 3
    assert tree.find_max() == 8


# --- BST vs AVL: однаковий результат, різні гарантії ---

@pytest.mark.parametrize("keys", ALL_SHAPES)
def test_bst_and_avl_agree(keys):
    bst = _build(BST, keys)
    avl = _build(AVL, keys)
    assert bst.find_min() == avl.find_min()
    assert bst.find_max() == avl.find_max()
    assert bst.tree_sum() == avl.tree_sum()


# --- AVL-специфіка: інваріант балансу і логарифмічна висота ---

def _assert_avl_invariant(node):
    """Рекурсивно перевіряє, що |balance| <= 1 у кожному вузлі."""
    if node is None:
        return
    assert abs(AVL._balance(node)) <= 1, f"порушено баланс у вузлі {node.key}"
    _assert_avl_invariant(node.left)
    _assert_avl_invariant(node.right)


@pytest.mark.parametrize("keys", [ASCENDING, DESCENDING])
def test_avl_stays_balanced(keys):
    avl = _build(AVL, keys)
    _assert_avl_invariant(avl.root)
    assert avl.root.height == 4  # 15 вузлів: log2(15)≈3.9 → висота 4, а не 15


def test_avl_beats_bst_on_worst_case():
    """На зростаючому вводі BST вироджується в список, AVL лишається низьким."""
    bst = _build(BST, ASCENDING)
    avl = _build(AVL, ASCENDING)
    _, bst_path = bst.find_max_with_path()
    _, avl_path = avl.find_max_with_path()
    assert len(bst_path) - 1 == 14  # BST: 14 кроків — вироджений список
    assert len(avl_path) - 1 == 3   # AVL: 3 кроки завдяки обертанням

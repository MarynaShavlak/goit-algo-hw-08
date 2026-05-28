"""Двійкове дерево пошуку без балансування.

Клас :class:`BST` об'єднує усі операції, потрібні для домашньої роботи:

* :meth:`BST.find_min` / :meth:`BST.find_max` — найменше і найбільше
  значення (Завдання 1);
* :meth:`BST.tree_sum` / :meth:`BST.tree_sum_iter` — сума всіх значень
  (Завдання 2);
* :meth:`BST.insert` — вставка ключа (дублікати ігноруються);
* допоміжні ``*_with_path`` і ``*_steps`` версії — повертають шлях
  від кореня і покроковий журнал для візуалізації.

Параметр конструктора ``verbose=True`` друкує повідомлення при кожній
вставці — корисно для демонстрацій.

Складність базових операцій:

* ``find_min`` / ``find_max`` — ``O(h)`` часу, ``O(1)`` пам'яті
  (ітеративна) або ``O(h)`` пам'яті (рекурсивна).
* ``tree_sum`` — ``O(n)`` часу і ``O(h)`` пам'яті.

Де ``h`` — висота дерева. У звичайному BST в найгіршому випадку
``h = O(n)`` (вироджений у список), тому для гарантованої логарифмічної
поведінки існує AVL — гл. :mod:`trees.avl`.
"""

from __future__ import annotations

from typing import List, Optional, Tuple


class BSTNode:
    """Вузол двійкового дерева пошуку."""

    __slots__ = ("key", "left", "right")

    def __init__(self, key: int) -> None:
        self.key: int = key
        self.left: Optional[BSTNode] = None
        self.right: Optional[BSTNode] = None


class BST:
    """Двійкове дерево пошуку без балансування."""

    def __init__(self, verbose: bool = False) -> None:
        self.root: Optional[BSTNode] = None
        self.verbose = verbose

    def _log(self, msg: str) -> None:
        if self.verbose:
            print(msg)

    # Вставка

    def insert(self, key: int) -> None:
        """Вставка ключа. Дублікати ігноруються."""
        self.root = self._insert(self.root, key)

    def _insert(self, node: Optional[BSTNode], key: int) -> BSTNode:
        if node is None:
            self._log(f"Вузол {key} вставлено")
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    # Завдання 1: find_min / find_max

    def find_min(self) -> int:
        """Ітеративний пошук мінімуму. ``O(h)`` часу, ``O(1)`` пам'яті."""
        if self.root is None:
            raise ValueError("Дерево порожнє — мінімуму не існує")
        node = self.root
        while node.left is not None:
            node = node.left
        return node.key

    def find_min_rec(self) -> int:
        """Рекурсивний пошук мінімуму. ``O(h)`` пам'яті (стек)."""
        if self.root is None:
            raise ValueError("Дерево порожнє — мінімуму не існує")
        return self._find_min_rec(self.root)

    @staticmethod
    def _find_min_rec(node: BSTNode) -> int:
        if node.left is None:
            return node.key
        return BST._find_min_rec(node.left)

    def find_max(self) -> int:
        """Ітеративний пошук максимуму. ``O(h)`` часу, ``O(1)`` пам'яті."""
        if self.root is None:
            raise ValueError("Дерево порожнє — максимуму не існує")
        node = self.root
        while node.right is not None:
            node = node.right
        return node.key

    def find_max_rec(self) -> int:
        """Рекурсивний пошук максимуму. ``O(h)`` пам'яті (стек)."""
        if self.root is None:
            raise ValueError("Дерево порожнє — максимуму не існує")
        return self._find_max_rec(self.root)

    @staticmethod
    def _find_max_rec(node: BSTNode) -> int:
        if node.right is None:
            return node.key
        return BST._find_max_rec(node.right)

    # --- версії, що повертають шлях (для візуалізації) ---

    def find_min_with_path(self) -> Tuple[Optional[int], List[int]]:
        """Повертає ``(мінімум, шлях від кореня)`` — для візуалізації."""
        return self._with_path(direction="left")

    def find_max_with_path(self) -> Tuple[Optional[int], List[int]]:
        """Повертає ``(максимум, шлях від кореня)`` — для візуалізації."""
        return self._with_path(direction="right")

    def _with_path(self, direction: str) -> Tuple[Optional[int], List[int]]:
        """Спільна реалізація: йде в один бік (``left``/``right``) до кінця."""
        if self.root is None:
            return None, []
        node = self.root
        path = [node.key]
        while getattr(node, direction) is not None:
            node = getattr(node, direction)
            path.append(node.key)
        return node.key, path

    # --- покроковий журнал (для демонстрацій) ---

    def find_min_steps(self) -> List[dict]:
        """Покроковий журнал пошуку мінімуму — для демонстрацій."""
        return self._direction_steps(direction="left")

    def find_max_steps(self) -> List[dict]:
        """Покроковий журнал пошуку максимуму — для демонстрацій."""
        return self._direction_steps(direction="right")

    def _direction_steps(self, direction: str) -> List[dict]:
        steps: List[dict] = []
        if self.root is None:
            return steps
        attr = direction  # "left" або "right"
        word = "лівого" if direction == "left" else "правого"
        side = "ліворуч" if direction == "left" else "праворуч"
        target = "Мінімум" if direction == "left" else "Максимум"

        node = self.root
        path: List[int] = []
        while True:
            path.append(node.key)
            child = getattr(node, attr)
            if child is None:
                steps.append({
                    "current": node.key, "path": list(path),
                    "action": (
                        f"У вузла {node.key} НЕМАЄ {word} нащадка → "
                        f"зупиняємось. {target} = {node.key}"
                    ),
                    "done": True,
                })
                break
            steps.append({
                "current": node.key, "path": list(path),
                "action": (
                    f"У вузла {node.key} є {word} нащадок "
                    f"({child.key}) → йдемо {side}"
                ),
                "done": False,
            })
            node = child
        return steps

    # Завдання 2: tree_sum

    def tree_sum(self) -> int:
        """Сума всіх ключів. Рекурсивний обхід. ``O(n)`` часу, ``O(h)`` пам'яті."""
        return self._sum(self.root)

    @staticmethod
    def _sum(node: Optional[BSTNode]) -> int:
        if node is None:
            return 0
        return node.key + BST._sum(node.left) + BST._sum(node.right)

    def tree_sum_iter(self) -> int:
        """Ітеративна версія через явний стек — безпечна для глибоких дерев."""
        total = 0
        stack: List[BSTNode] = [self.root] if self.root else []
        while stack:
            node = stack.pop()
            total += node.key
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return total
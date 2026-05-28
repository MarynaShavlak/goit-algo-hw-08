"""Двійкове дерево пошуку (BST) без балансування.

Тут зібрані операції для домашньої роботи: пошук мінімуму й максимуму
(Завдання 1), сума всіх ключів (Завдання 2) і вставка. Додатково є методи
*_with_path і *_steps — вони повертають шлях від кореня та покроковий
журнал, які потрібні демонстраціям для малювання.

verbose=True у конструкторі вмикає друк кожної вставки.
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
        """Найменший ключ: від кореня весь час ідемо ліворуч."""
        if self.root is None:
            raise ValueError("Дерево порожнє — мінімуму не існує")
        node = self.root
        while node.left is not None:
            node = node.left
        return node.key

    def find_min_rec(self) -> int:
        """Те саме, що find_min, тільки рекурсивно."""
        if self.root is None:
            raise ValueError("Дерево порожнє — мінімуму не існує")
        return self._find_min_rec(self.root)

    @staticmethod
    def _find_min_rec(node: BSTNode) -> int:
        if node.left is None:
            return node.key
        return BST._find_min_rec(node.left)

    def find_max(self) -> int:
        """Найбільший ключ: від кореня весь час ідемо праворуч."""
        if self.root is None:
            raise ValueError("Дерево порожнє — максимуму не існує")
        node = self.root
        while node.right is not None:
            node = node.right
        return node.key

    def find_max_rec(self) -> int:
        """Те саме, що find_max, тільки рекурсивно."""
        if self.root is None:
            raise ValueError("Дерево порожнє — максимуму не існує")
        return self._find_max_rec(self.root)

    @staticmethod
    def _find_max_rec(node: BSTNode) -> int:
        if node.right is None:
            return node.key
        return BST._find_max_rec(node.right)

    # Версії зі шляхом (для візуалізації)

    def find_min_with_path(self) -> Tuple[Optional[int], List[int]]:
        """Повертає (мінімум, шлях від кореня) — потрібно для малюнків."""
        return self._with_path(direction="left")

    def find_max_with_path(self) -> Tuple[Optional[int], List[int]]:
        """Повертає (максимум, шлях від кореня) — потрібно для малюнків."""
        return self._with_path(direction="right")

    def _with_path(self, direction: str) -> Tuple[Optional[int], List[int]]:
        """Спільне для min/max: йдемо в один бік (left/right) до кінця."""
        if self.root is None:
            return None, []
        node = self.root
        path = [node.key]
        while getattr(node, direction) is not None:
            node = getattr(node, direction)
            path.append(node.key)
        return node.key, path

    # Покроковий журнал (для демонстрацій)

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
        """Сума всіх ключів (рекурсивний обхід)."""
        return self._sum(self.root)

    @staticmethod
    def _sum(node: Optional[BSTNode]) -> int:
        if node is None:
            return 0
        return node.key + BST._sum(node.left) + BST._sum(node.right)

    def tree_sum_iter(self) -> int:
        """Те саме без рекурсії, через явний стек (для дуже глибоких дерев)."""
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
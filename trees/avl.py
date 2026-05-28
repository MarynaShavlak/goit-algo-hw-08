"""AVL-дерево: BST з автоматичним балансуванням після кожної вставки."""

from __future__ import annotations

from typing import Optional

from trees.bst import BST


class AVLNode:
    """Вузол AVL-дерева (додає поле height до звичайного вузла)."""

    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key: int) -> None:
        self.key: int = key
        self.left: Optional[AVLNode] = None
        self.right: Optional[AVLNode] = None
        self.height: int = 1


class AVL(BST):
    """AVL-дерево з автоматичним балансуванням.

    Успадковує від BST усі операції пошуку і суми (find_min/find_max/
    tree_sum та їхні допоміжні версії) — вони ідентичні, бо працюють на
    тій самій BST-інваріанті. AVL лише перевизначає вставку: після неї
    відновлюється баланс через обертання.
    """

    # Службові: висота, баланс, обертання

    @staticmethod
    def _height(node: Optional[AVLNode]) -> int:
        return node.height if node else 0

    @staticmethod
    def _balance(node: Optional[AVLNode]) -> int:
        return AVL._height(node.left) - AVL._height(node.right) if node else 0

    def _rotate_left(self, z: AVLNode) -> AVLNode:
        self._log(f"  ↻ Ліве обертання навколо вузла {z.key}")
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        z.height = 1 + max(self._height(z.left), self._height(z.right))
        y.height = 1 + max(self._height(y.left), self._height(y.right))
        return y

    def _rotate_right(self, y: AVLNode) -> AVLNode:
        self._log(f"  ↺ Праве обертання навколо вузла {y.key}")
        x = y.left
        T3 = x.right
        x.right = y
        y.left = T3
        y.height = 1 + max(self._height(y.left), self._height(y.right))
        x.height = 1 + max(self._height(x.left), self._height(x.right))
        return x

    # Вставка з балансуванням (перевизначає BST._insert)

    def _insert(self, node: Optional[AVLNode], key: int) -> AVLNode:
        if node is None:
            self._log(f"Вузол {key} вставлено")
            return AVLNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node

        node.height = 1 + max(self._height(node.left), self._height(node.right))
        balance = self._balance(node)

        # Чотири випадки балансування
        if balance > 1 and key < node.left.key:
            self._log(f"  LL ситуація на вузлі {node.key}")
            return self._rotate_right(node)
        if balance < -1 and key > node.right.key:
            self._log(f"  RR ситуація на вузлі {node.key}")
            return self._rotate_left(node)
        if balance > 1 and key > node.left.key:
            self._log(f"  LR ситуація на вузлі {node.key}")
            node.left = self._rotate_left(node.left)

            return self._rotate_right(node)
        if balance < -1 and key < node.right.key:
            self._log(f"  RL ситуація на вузлі {node.key}")
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node
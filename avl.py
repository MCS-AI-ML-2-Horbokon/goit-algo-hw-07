from __future__ import annotations
from typing import Any, Iterable
import random


class AVLNode:
    key: Any
    left: AVLNode | None
    right: AVLNode | None
    height: int

    def __init__(self, key: Any) -> None:
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

    def __str__(self, level: int = 0, prefix: str = "Root: "):
        node = "    " * level + prefix + str(self.key) + "\n"
        left = self.left.__str__(level + 1, f"L{level + 1}: ") if self.left else ""
        right = self.right.__str__(level + 1, f"R{level + 1}: ") if self.right else ""
        return node + left + right


def get_height(node: AVLNode | None) -> int:
    if not node:
        return 0
    return node.height


def get_balance(node: AVLNode | None) -> int:
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)


def left_rotate(old_root: AVLNode) -> AVLNode:
    assert old_root.right is not None
    new_root = old_root.right
    transferred_subtree = new_root.left
    new_root.left = old_root
    old_root.right = transferred_subtree
    old_root.height = 1 + max(get_height(old_root.left), get_height(old_root.right))
    new_root.height = 1 + max(get_height(new_root.left), get_height(new_root.right))
    return new_root


def right_rotate(old_root: AVLNode) -> AVLNode:
    assert old_root.left is not None
    new_root = old_root.left
    transferred_subtree = new_root.right
    new_root.right = old_root
    old_root.left = transferred_subtree
    old_root.height = 1 + max(get_height(old_root.left), get_height(old_root.right))
    new_root.height = 1 + max(get_height(new_root.left), get_height(new_root.right))
    return new_root


def insert(root: AVLNode | None, key: Any) -> AVLNode:
    if not root:
        return AVLNode(key)
    elif key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)

    root.height = 1 + max(get_height(root.left), get_height(root.right))
    balance = get_balance(root)

    if balance > 1:
        assert root.left is not None
        if get_balance(root.left) >= 0:  # Left Left
            return right_rotate(root)
        else:  # Left Right (left child is right-heavy)
            root.left = left_rotate(root.left)
            return right_rotate(root)

    if balance < -1:
        assert root.right is not None
        if get_balance(root.right) <= 0:  # Right Right
            return left_rotate(root)
        else:  # Right Left (right child is left-heavy)
            root.right = right_rotate(root.right)
            return left_rotate(root)

    return root


def convert_to_tree(data: Iterable[int]) -> AVLNode | None:
    root = None
    for i in data:
        root = insert(root, i)

    return root


if __name__ == "__main__":
    data = list(range(1, 15))
    random.seed(42)
    random.shuffle(data)
    root = convert_to_tree(data)
    print(root)

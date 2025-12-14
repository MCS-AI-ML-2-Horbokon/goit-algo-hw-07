from typing import Any
from avl import AVLNode, convert_to_tree


def min_key(node: AVLNode | None) -> Any | None:
    if node is None:
        return None

    while node.left:
        node = node.left

    return node.key


if __name__ == "__main__":
    assert min_key(convert_to_tree([])) is None # empty
    assert min_key(convert_to_tree([42])) == 42 # single
    assert min_key(convert_to_tree([3, 5, 8])) == 3 # odd
    assert min_key(convert_to_tree([3, 5, 8, 13])) == 3 # even
    assert min_key(convert_to_tree([1, 1, 2, 3, 5, 8])) == 1 # duplicates

from typing import Any
from avl import AVLNode, convert_to_tree


def key_sum(node: AVLNode | None) -> Any:
    if node is None:
        return 0

    return key_sum(node.left) + key_sum(node.right) + node.key


if __name__ == "__main__":
    assert key_sum(convert_to_tree([])) == 0 # empty
    assert key_sum(convert_to_tree([42])) == 42 # single
    assert key_sum(convert_to_tree([3, 5, 8])) == 16 # odd
    assert key_sum(convert_to_tree([3, 5, 8, 13])) == 29 # even
    assert key_sum(convert_to_tree([1, 1, 2, 3, 5, 8])) == 20 # duplicates

from typing import Any
from avl import AVLNode, convert_to_tree


def max_key(node: AVLNode | None) -> Any | None:
    if node is None:
        return None

    while node.right:
        node = node.right

    return node.key


if __name__ == "__main__":
    assert max_key(convert_to_tree([])) is None # empty
    assert max_key(convert_to_tree([42])) == 42 # single
    assert max_key(convert_to_tree([3, 5, 8])) == 8 # odd
    assert max_key(convert_to_tree([3, 5, 8, 13])) == 13 # even
    assert max_key(convert_to_tree([1, 2, 3, 5, 8, 8])) == 8 # duplicates

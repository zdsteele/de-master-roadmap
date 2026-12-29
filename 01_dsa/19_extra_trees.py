"""19 Extra Trees  (12 problems)
From a public 150-question interview list: the ones the earlier files did not have.
"""
from typing import List, Optional
from harness import build_tree, run, T, tree_to_level, TreeNode


def serialize_round_trip(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """Serialize and Deserialize Binary Tree — LC 297 · Hard
    Task. Write serialize(root) -> str and deserialize(text) -> root inside this function (any
        format you like), and return deserialize(serialize(root)). The result must be the same tree.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. The root of an identical tree rebuilt from your text.
    Example. [1,2,3,None,None,4,5] → the same tree
    """
    raise NotImplementedError


def build_tree_from_orders(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    """Construct Binary Tree from Preorder and Inorder Traversal — LC 105 · Medium
    Task. Rebuild the binary tree (all values distinct) from its preorder and inorder lists. Return
        the root (TreeNode).
    Input. `preorder` and `inorder`, the same tree's values listed in those two orders. Use the
        `TreeNode` class to build nodes. Examples write the resulting tree level by level, with
        `None` for a missing child.
    Output. The root `TreeNode`.
    Example. [3,9,20,15,7], [9,3,15,20,7] → [3,9,20,None,None,15,7]
    """
    raise NotImplementedError


def boundary(root: Optional[TreeNode]) -> List[int]:
    """Boundary of a Binary Tree · Medium
    Task. Return the values round the outside, anticlockwise: the root, the left edge (no leaves),
        all leaves left to right, then the right edge bottom-up (no leaves).
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. A list of values.
    Example. [1,2,3,4,5,6,7] → [1,2,4,5,6,7,3]
    """
    raise NotImplementedError


def right_side_view(root: Optional[TreeNode]) -> List[int]:
    """Binary Tree Right Side View — LC 199 · Medium
    Task. Return the values you would see looking from the right: the last node of each level, top
        down.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. A list of values, one per level.
    Example. [1,2,3,None,5,None,4] → [1,3,4]
    """
    raise NotImplementedError


def left_side_view(root: Optional[TreeNode]) -> List[int]:
    """Left View of a Binary Tree · Easy
    Task. Return the first node of each level, top down.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. A list of values, one per level.
    Example. [1,2,3,None,5,None,4] → [1,2,5]
    """
    raise NotImplementedError


def tree_to_dll(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """Binary Tree to Doubly Linked List · Medium
    Task. Relink the nodes into a doubly linked list in inorder, using .left as previous and .right
        as next. Return the head node.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. The first node of the linked list.
    Example. [10,12,15,25,30,36] → list 25,12,30,10,36,15
    """
    raise NotImplementedError


def nodes_at_distance_k(root: Optional[TreeNode], k: int) -> List[int]:
    """Nodes at Distance K from the Root · Easy
    Task. Return the values of all nodes exactly k edges below the root, left to right.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child. `k`, how far down (the root is 0).
    Output. A list of values (empty if the tree is not that deep).
    Example. [1,2,3,4,5,None,8], k=2 → [4,5,8]
    """
    raise NotImplementedError


def zigzag_level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """Binary Tree Zigzag Level Order Traversal — LC 103 · Medium
    Task. Return the values level by level, alternating direction: left-to-right, then
        right-to-left, and so on.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. A list of lists, one per level.
    Example. [3,9,20,None,None,15,7] → [[3],[20,9],[15,7]]
    """
    raise NotImplementedError


def binary_tree_paths(root: Optional[TreeNode]) -> List[str]:
    """Binary Tree Paths — LC 257 · Easy
    Task. Return every root-to-leaf path as a string like '1->2->5', leftmost leaf first.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. A list of strings.
    Example. [1,2,3,None,5] → ['1->2->5','1->3']
    """
    raise NotImplementedError


def flatten(root: Optional[TreeNode]) -> None:
    """Flatten Binary Tree to Linked List — LC 114 · Medium
    Task. Rearrange the tree in place into a chain along .right, in preorder, with every .left set
        to None. Return nothing; the root is checked.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. Nothing. Change the tree itself.
    Example. [1,2,5,3,4,None,6] → 1,2,3,4,5,6 down the right side
    """
    raise NotImplementedError


def diagonal_order_tree(root: Optional[TreeNode]) -> List[int]:
    """Diagonal Traversal of a Binary Tree · Medium
    Task. Nodes reached by going right stay on the same diagonal; going left starts the next one.
        Return diagonal by diagonal, each in preorder.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. One flat list of values.
    Example. [8,3,10,1,6,None,14,None,None,4,7,13] → [8,10,14,3,6,7,13,1,4]
    """
    raise NotImplementedError


def bottom_view(root: Optional[TreeNode]) -> List[int]:
    """Bottom View of a Binary Tree · Medium
    Task. For each vertical column (left child is -1, right is +1), give the lowest node; when two
        share the lowest spot, the one later in level order. Left to right.
    Input. `root` is the top `TreeNode` of a binary tree (each node has `.val`, `.left`, `.right`),
        or `None`. Examples write a tree as a list read level by level, with `None` for a missing
        child.
    Output. A list of values, one per column.
    Example. [20,8,22,5,3,None,25,None,None,10,14] → [5,10,3,14,25]
    """
    raise NotImplementedError


# ---------------------------------------------------------------- tests (the expected answers are written out, so nothing here solves a problem)
def _same(fn):
    return lambda level: tree_to_level(fn(build_tree(level)))


def _built(fn):
    return lambda a, b: tree_to_level(fn(a, b))


def _tree(fn):
    return lambda level: fn(build_tree(level))


def _dll(fn):
    def check(level):
        node, out, prev = fn(build_tree(level)), [], None
        while node and len(out) <= len(level):
            if node.left is not prev:
                return 'a .left pointer is wrong'
            out.append(node.val)
            prev, node = node, node.right
        return out
    return check


def _tree_k(fn):
    return lambda level, k: fn(build_tree(level), k)


def _inplace(fn):
    def check(level):
        root = build_tree(level)
        fn(root)
        return tree_to_level(root)
    return check


if __name__ == "__main__":
    run(
        T("serialize_round_trip", _same(serialize_round_trip), [
            (([1, 2, 3, None, None, 4, 5],), [1, 2, 3, None, None, 4, 5]),
            (([],), []),
            (([1, None, 2],), [1, None, 2]),
            (([2, 1, None, 20, 12, None, None, 4],), [2, 1, None, 20, 12, None, None, 4]),
            (([13, None, 17, 2],), [13, None, 17, 2]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [9, 4, 17, 29, 7, 1]),
            (([18],), [18]),
            (([17, 3, 11],), [17, 3, 11]),
            (([17, 21, 15],), [17, 21, 15]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [27, None, 22, 5, 25, 7, 9, None, 11]),
            (([10, None, 24],), [10, None, 24]),
            (([],), []),
            (([24],), [24]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [19, 11, 22, None, None, 27, 10, None, 26, 25, 18]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [14, 0, 11, 21, None, 12, 22, 9]),
            (([4, 8, 17, 12, 14, 5, 2],), [4, 8, 17, 12, 14, 5, 2]),
            (([5, None, 2, None, 4],), [5, None, 2, None, 4]),
            (([9, None, 8],), [9, None, 8]),
            (([22, 4, 10, 18, 19],), [22, 4, 10, 18, 19]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [12, 17, 25, 21, 24, None, 27, 28]),
            (([10],), [10]),
            (([],), []),
            (([0],), [0]),
            (([3, 17],), [3, 17]),
            (([],), []),
            (([27],), [27]),
            (([4, 12, 19],), [4, 12, 19]),
            (([9, None, 14, 27, 3, 15],), [9, None, 14, 27, 3, 15]),
            (([0, None, 16],), [0, None, 16]),
            (([0, 29, 17, 22, None, 4],), [0, 29, 17, 22, None, 4]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [16, 26, None, 17, 7, 24, 29, 5, 11]),
            (([15, 16, None, None, 6],), [15, 16, None, None, 6])]),
        T("build_tree_from_orders", _built(build_tree_from_orders), [
            (([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]), [3, 9, 20, None, None, 15, 7]),
            (([-1], [-1]), [-1]),
            (([1, 2], [2, 1]), [1, 2]),
            (([2, 1, 20, 12, 4], [20, 1, 4, 12, 2]), [2, 1, None, 20, 12, None, None, 4]),
            (([13, 17, 2], [13, 2, 17]), [13, None, 17, 2]),
            (([], []), []),
            (([9, 4, 29, 7, 17, 1], [29, 4, 7, 9, 1, 17]), [9, 4, 17, 29, 7, 1]),
            (([18], [18]), [18]),
            (([17, 3, 11], [3, 17, 11]), [17, 3, 11]),
            (([17, 21, 15], [21, 17, 15]), [17, 21, 15]),
            (([27, 22, 5, 7, 9, 25, 11], [27, 7, 5, 9, 22, 25, 11]), [27, None, 22, 5, 25, 7, 9, None, 11]),
            (([10, 24], [10, 24]), [10, None, 24]),
            (([], []), []),
            (([24], [24]), [24]),
            (([19, 11, 22, 27, 26, 10, 25, 18], [11, 19, 27, 26, 22, 25, 10, 18]), [19, 11, 22, None, None, 27, 10, None, 26, 25, 18]),
            (([14, 0, 21, 9, 11, 12, 22], [9, 21, 0, 14, 12, 11, 22]), [14, 0, 11, 21, None, 12, 22, 9]),
            (([4, 8, 12, 14, 17, 5, 2], [12, 8, 14, 4, 5, 17, 2]), [4, 8, 17, 12, 14, 5, 2]),
            (([5, 2, 4], [5, 2, 4]), [5, None, 2, None, 4]),
            (([9, 8], [9, 8]), [9, None, 8]),
            (([22, 4, 18, 19, 10], [18, 4, 19, 22, 10]), [22, 4, 10, 18, 19]),
            (([12, 17, 21, 28, 24, 25, 27], [28, 21, 17, 24, 12, 25, 27]), [12, 17, 25, 21, 24, None, 27, 28]),
            (([10], [10]), [10]),
            (([], []), []),
            (([0], [0]), [0]),
            (([3, 17], [17, 3]), [3, 17]),
            (([], []), []),
            (([27], [27]), [27]),
            (([4, 12, 19], [12, 4, 19]), [4, 12, 19]),
            (([9, 14, 27, 15, 3], [9, 15, 27, 14, 3]), [9, None, 14, 27, 3, 15]),
            (([0, 16], [0, 16]), [0, None, 16]),
            (([0, 29, 22, 17, 4], [22, 29, 0, 4, 17]), [0, 29, 17, 22, None, 4]),
            (([16, 26, 17, 24, 29, 7, 5, 11], [24, 17, 29, 26, 5, 7, 11, 16]), [16, 26, None, 17, 7, 24, 29, 5, 11]),
            (([15, 16, 6], [16, 6, 15]), [15, 16, None, None, 6])]),
        T("boundary", _tree(boundary), [
            (([1, 2, 3, 4, 5, 6, 7],), [1, 2, 4, 5, 6, 7, 3]),
            (([1],), [1]),
            (([1, None, 2, 3, 4],), [1, 3, 4, 2]),
            (([2, 1, None, 20, 12, None, None, 4],), [2, 1, 20, 4]),
            (([13, None, 17, 2],), [13, 2, 17]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [9, 4, 29, 7, 1, 17]),
            (([18],), [18]),
            (([17, 3, 11],), [17, 3, 11]),
            (([17, 21, 15],), [17, 21, 15]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [27, 7, 9, 11, 25, 22]),
            (([10, None, 24],), [10, 24]),
            (([],), []),
            (([24],), [24]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [19, 11, 26, 25, 18, 10, 22]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [14, 0, 21, 9, 12, 22, 11]),
            (([4, 8, 17, 12, 14, 5, 2],), [4, 8, 12, 14, 5, 2, 17]),
            (([5, None, 2, None, 4],), [5, 4, 2]),
            (([9, None, 8],), [9, 8]),
            (([22, 4, 10, 18, 19],), [22, 4, 18, 19, 10]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [12, 17, 21, 28, 24, 27, 25]),
            (([10],), [10]),
            (([],), []),
            (([0],), [0]),
            (([3, 17],), [3, 17]),
            (([],), []),
            (([27],), [27]),
            (([4, 12, 19],), [4, 12, 19]),
            (([9, None, 14, 27, 3, 15],), [9, 15, 3, 14]),
            (([0, None, 16],), [0, 16]),
            (([0, 29, 17, 22, None, 4],), [0, 29, 22, 4, 17]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [16, 26, 17, 24, 29, 5, 11]),
            (([15, 16, None, None, 6],), [15, 16, 6])]),
        T("right_side_view", _tree(right_side_view), [
            (([1, 2, 3, None, 5, None, 4],), [1, 3, 4]),
            (([],), []),
            (([1, 2],), [1, 2]),
            (([2, 1, None, 20, 12, None, None, 4],), [2, 1, 12, 4]),
            (([13, None, 17, 2],), [13, 17, 2]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [9, 17, 1]),
            (([18],), [18]),
            (([17, 3, 11],), [17, 11]),
            (([17, 21, 15],), [17, 15]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [27, 22, 25, 11]),
            (([10, None, 24],), [10, 24]),
            (([],), []),
            (([24],), [24]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [19, 22, 10, 18]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [14, 11, 22, 9]),
            (([4, 8, 17, 12, 14, 5, 2],), [4, 17, 2]),
            (([5, None, 2, None, 4],), [5, 2, 4]),
            (([9, None, 8],), [9, 8]),
            (([22, 4, 10, 18, 19],), [22, 10, 19]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [12, 25, 27, 28]),
            (([10],), [10]),
            (([],), []),
            (([0],), [0]),
            (([3, 17],), [3, 17]),
            (([],), []),
            (([27],), [27]),
            (([4, 12, 19],), [4, 19]),
            (([9, None, 14, 27, 3, 15],), [9, 14, 3, 15]),
            (([0, None, 16],), [0, 16]),
            (([0, 29, 17, 22, None, 4],), [0, 17, 4]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [16, 26, 7, 11]),
            (([15, 16, None, None, 6],), [15, 16, 6])]),
        T("left_side_view", _tree(left_side_view), [
            (([1, 2, 3, None, 5, None, 4],), [1, 2, 5]),
            (([],), []),
            (([1, None, 3],), [1, 3]),
            (([2, 1, None, 20, 12, None, None, 4],), [2, 1, 20, 4]),
            (([13, None, 17, 2],), [13, 17, 2]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [9, 4, 29]),
            (([18],), [18]),
            (([17, 3, 11],), [17, 3]),
            (([17, 21, 15],), [17, 21]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [27, 22, 5, 7]),
            (([10, None, 24],), [10, 24]),
            (([],), []),
            (([24],), [24]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [19, 11, 27, 26]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [14, 0, 21, 9]),
            (([4, 8, 17, 12, 14, 5, 2],), [4, 8, 12]),
            (([5, None, 2, None, 4],), [5, 2, 4]),
            (([9, None, 8],), [9, 8]),
            (([22, 4, 10, 18, 19],), [22, 4, 18]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [12, 17, 21, 28]),
            (([10],), [10]),
            (([],), []),
            (([0],), [0]),
            (([3, 17],), [3, 17]),
            (([],), []),
            (([27],), [27]),
            (([4, 12, 19],), [4, 12]),
            (([9, None, 14, 27, 3, 15],), [9, 14, 27, 15]),
            (([0, None, 16],), [0, 16]),
            (([0, 29, 17, 22, None, 4],), [0, 29, 22]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [16, 26, 17, 24]),
            (([15, 16, None, None, 6],), [15, 16, 6])]),
        T("tree_to_dll", _dll(tree_to_dll), [
            (([10, 12, 15, 25, 30, 36],), [25, 12, 30, 10, 36, 15]),
            (([],), []),
            (([1],), [1]),
            (([2, 1, None, 20, 12, None, None, 4],), [20, 1, 4, 12, 2]),
            (([13, None, 17, 2],), [13, 2, 17]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [29, 4, 7, 9, 1, 17]),
            (([18],), [18]),
            (([17, 3, 11],), [3, 17, 11]),
            (([17, 21, 15],), [21, 17, 15]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [27, 7, 5, 9, 22, 25, 11]),
            (([10, None, 24],), [10, 24]),
            (([],), []),
            (([24],), [24]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [11, 19, 27, 26, 22, 25, 10, 18]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [9, 21, 0, 14, 12, 11, 22]),
            (([4, 8, 17, 12, 14, 5, 2],), [12, 8, 14, 4, 5, 17, 2]),
            (([5, None, 2, None, 4],), [5, 2, 4]),
            (([9, None, 8],), [9, 8]),
            (([22, 4, 10, 18, 19],), [18, 4, 19, 22, 10]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [28, 21, 17, 24, 12, 25, 27]),
            (([10],), [10]),
            (([],), []),
            (([0],), [0]),
            (([3, 17],), [17, 3]),
            (([],), []),
            (([27],), [27]),
            (([4, 12, 19],), [12, 4, 19]),
            (([9, None, 14, 27, 3, 15],), [9, 15, 27, 14, 3]),
            (([0, None, 16],), [0, 16]),
            (([0, 29, 17, 22, None, 4],), [22, 29, 0, 4, 17]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [24, 17, 29, 26, 5, 7, 11, 16]),
            (([15, 16, None, None, 6],), [16, 6, 15])]),
        T("nodes_at_distance_k", _tree_k(nodes_at_distance_k), [
            (([1, 2, 3, 4, 5, None, 8], 2), [4, 5, 8]),
            (([1], 0), [1]),
            (([1], 3), []),
            (([2, 1, None, 20, 12, None, None, 4], 1), [1]),
            (([17], 3), []),
            (([], 0), []),
            (([1, 18, 20], 1), [18, 20]),
            (([], 1), []),
            (([3, 17, 4, 13], 0), [3]),
            (([17, 3, 11], 1), [3, 11]),
            (([18, 14, 10, None, None, 24, None, 13, 17, 21], 3), [13, 17]),
            (([16, 3, 2, None, 19], 0), [16]),
            (([24], 2), []),
            (([18, 15, None, None, 19, 11, None, 22], 2), [19]),
            (([14, 0, 11, 21, None, 12, 22, 9], 3), [9]),
            (([5], 3), []),
            (([29, 13, 26, 4, 8, 17], 1), [13, 26]),
            (([5], 1), []),
            (([0, 7, 21], 2), []),
            (([17, 13, 4, 0], 0), [17]),
            (([12, 17, 25, 21, 24, None, 27, 28], 0), [12]),
            (([18, None, 0, 3, None, 1, 19], 1), [0]),
            (([3, None, 15, 19, 11], 2), [19, 11]),
            (([4], 0), [4]),
            (([22, None, 26, 15, 8, None, 23], 0), [22]),
            (([11, 16, 8, None, 22, 2, 27, 20, 9], 1), [16, 8]),
            (([23, 12, None, 26], 0), [23]),
            (([], 2), []),
            (([23, 14, 11, 19, None, None, None, None, 22, 6, 8], 3), [22]),
            (([21, None, 26, 2, None, 20, 25], 2), [2]),
            (([25], 3), []),
            (([4, None, 25, 5, 28, 2, 23, 12], 2), [5, 28]),
            (([4, None, 17], 0), [4])]),
        T("zigzag_level_order", _tree(zigzag_level_order), [
            (([3, 9, 20, None, None, 15, 7],), [[3], [20, 9], [15, 7]]),
            (([],), []),
            (([2, 1, None, 20, 12, None, None, 4],), [[2], [1], [20, 12], [4]]),
            (([13, None, 17, 2],), [[13], [17], [2]]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [[9], [17, 4], [29, 7, 1]]),
            (([18],), [[18]]),
            (([17, 3, 11],), [[17], [11, 3]]),
            (([17, 21, 15],), [[17], [15, 21]]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [[27], [22], [5, 25], [11, 9, 7]]),
            (([10, None, 24],), [[10], [24]]),
            (([],), []),
            (([24],), [[24]]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [[19], [22, 11], [27, 10], [18, 25, 26]]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [[14], [11, 0], [21, 12, 22], [9]]),
            (([4, 8, 17, 12, 14, 5, 2],), [[4], [17, 8], [12, 14, 5, 2]]),
            (([5, None, 2, None, 4],), [[5], [2], [4]]),
            (([9, None, 8],), [[9], [8]]),
            (([22, 4, 10, 18, 19],), [[22], [10, 4], [18, 19]]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [[12], [25, 17], [21, 24, 27], [28]]),
            (([10],), [[10]]),
            (([],), []),
            (([0],), [[0]]),
            (([3, 17],), [[3], [17]]),
            (([],), []),
            (([27],), [[27]]),
            (([4, 12, 19],), [[4], [19, 12]]),
            (([9, None, 14, 27, 3, 15],), [[9], [14], [27, 3], [15]]),
            (([0, None, 16],), [[0], [16]]),
            (([0, 29, 17, 22, None, 4],), [[0], [17, 29], [22, 4]]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [[16], [26], [17, 7], [11, 5, 29, 24]]),
            (([15, 16, None, None, 6],), [[15], [16], [6]])]),
        T("binary_tree_paths", _tree(binary_tree_paths), [
            (([1, 2, 3, None, 5],), ['1->2->5', '1->3']),
            (([1],), ['1']),
            (([2, 1, None, 20, 12, None, None, 4],), ['2->1->20', '2->1->12->4']),
            (([13, None, 17, 2],), ['13->17->2']),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), ['9->4->29', '9->4->7', '9->17->1']),
            (([18],), ['18']),
            (([17, 3, 11],), ['17->3', '17->11']),
            (([17, 21, 15],), ['17->21', '17->15']),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), ['27->22->5->7', '27->22->5->9', '27->22->25->11']),
            (([10, None, 24],), ['10->24']),
            (([],), []),
            (([24],), ['24']),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), ['19->11', '19->22->27->26', '19->22->10->25', '19->22->10->18']),
            (([14, 0, 11, 21, None, 12, 22, 9],), ['14->0->21->9', '14->11->12', '14->11->22']),
            (([4, 8, 17, 12, 14, 5, 2],), ['4->8->12', '4->8->14', '4->17->5', '4->17->2']),
            (([5, None, 2, None, 4],), ['5->2->4']),
            (([9, None, 8],), ['9->8']),
            (([22, 4, 10, 18, 19],), ['22->4->18', '22->4->19', '22->10']),
            (([12, 17, 25, 21, 24, None, 27, 28],), ['12->17->21->28', '12->17->24', '12->25->27']),
            (([10],), ['10']),
            (([],), []),
            (([0],), ['0']),
            (([3, 17],), ['3->17']),
            (([],), []),
            (([27],), ['27']),
            (([4, 12, 19],), ['4->12', '4->19']),
            (([9, None, 14, 27, 3, 15],), ['9->14->27->15', '9->14->3']),
            (([0, None, 16],), ['0->16']),
            (([0, 29, 17, 22, None, 4],), ['0->29->22', '0->17->4']),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), ['16->26->17->24', '16->26->17->29', '16->26->7->5', '16->26->7->11']),
            (([15, 16, None, None, 6],), ['15->16->6'])]),
        T("flatten", _inplace(flatten), [
            (([1, 2, 5, 3, 4, None, 6],), [1, None, 2, None, 3, None, 4, None, 5, None, 6]),
            (([],), []),
            (([0],), [0]),
            (([2, 1, None, 20, 12, None, None, 4],), [2, None, 1, None, 20, None, 12, None, 4]),
            (([13, None, 17, 2],), [13, None, 17, None, 2]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [9, None, 4, None, 29, None, 7, None, 17, None, 1]),
            (([18],), [18]),
            (([17, 3, 11],), [17, None, 3, None, 11]),
            (([17, 21, 15],), [17, None, 21, None, 15]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [27, None, 22, None, 5, None, 7, None, 9, None, 25, None, 11]),
            (([10, None, 24],), [10, None, 24]),
            (([],), []),
            (([24],), [24]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [19, None, 11, None, 22, None, 27, None, 26, None, 10, None, 25, None, 18]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [14, None, 0, None, 21, None, 9, None, 11, None, 12, None, 22]),
            (([4, 8, 17, 12, 14, 5, 2],), [4, None, 8, None, 12, None, 14, None, 17, None, 5, None, 2]),
            (([5, None, 2, None, 4],), [5, None, 2, None, 4]),
            (([9, None, 8],), [9, None, 8]),
            (([22, 4, 10, 18, 19],), [22, None, 4, None, 18, None, 19, None, 10]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [12, None, 17, None, 21, None, 28, None, 24, None, 25, None, 27]),
            (([10],), [10]),
            (([],), []),
            (([0],), [0]),
            (([3, 17],), [3, None, 17]),
            (([],), []),
            (([27],), [27]),
            (([4, 12, 19],), [4, None, 12, None, 19]),
            (([9, None, 14, 27, 3, 15],), [9, None, 14, None, 27, None, 15, None, 3]),
            (([0, None, 16],), [0, None, 16]),
            (([0, 29, 17, 22, None, 4],), [0, None, 29, None, 22, None, 17, None, 4]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [16, None, 26, None, 17, None, 24, None, 29, None, 7, None, 5, None, 11]),
            (([15, 16, None, None, 6],), [15, None, 16, None, 6])]),
        T("diagonal_order_tree", _tree(diagonal_order_tree), [
            (([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13],), [8, 10, 14, 3, 6, 7, 13, 1, 4]),
            (([],), []),
            (([1, 2],), [1, 2]),
            (([2, 1, None, 20, 12, None, None, 4],), [2, 1, 12, 20, 4]),
            (([13, None, 17, 2],), [13, 17, 2]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [9, 17, 4, 7, 1, 29]),
            (([18],), [18]),
            (([17, 3, 11],), [17, 11, 3]),
            (([17, 21, 15],), [17, 15, 21]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [27, 22, 25, 11, 5, 9, 7]),
            (([10, None, 24],), [10, 24]),
            (([],), []),
            (([24],), [24]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [19, 22, 10, 18, 11, 27, 26, 25]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [14, 11, 22, 0, 12, 21, 9]),
            (([4, 8, 17, 12, 14, 5, 2],), [4, 17, 2, 8, 14, 5, 12]),
            (([5, None, 2, None, 4],), [5, 2, 4]),
            (([9, None, 8],), [9, 8]),
            (([22, 4, 10, 18, 19],), [22, 10, 4, 19, 18]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [12, 25, 27, 17, 24, 21, 28]),
            (([10],), [10]),
            (([],), []),
            (([0],), [0]),
            (([3, 17],), [3, 17]),
            (([],), []),
            (([27],), [27]),
            (([4, 12, 19],), [4, 19, 12]),
            (([9, None, 14, 27, 3, 15],), [9, 14, 3, 27, 15]),
            (([0, None, 16],), [0, 16]),
            (([0, 29, 17, 22, None, 4],), [0, 17, 29, 4, 22]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [16, 26, 7, 11, 17, 29, 5, 24]),
            (([15, 16, None, None, 6],), [15, 16, 6])]),
        T("bottom_view", _tree(bottom_view), [
            (([20, 8, 22, 5, 3, None, 25, None, None, 10, 14],), [5, 10, 3, 14, 25]),
            (([1, 2, 3, None, 4, 5],), [2, 5, 3]),
            (([],), []),
            (([2, 1, None, 20, 12, None, None, 4],), [20, 4, 12]),
            (([13, None, 17, 2],), [2, 17]),
            (([],), []),
            (([9, 4, 17, 29, 7, 1],), [29, 4, 1, 17]),
            (([18],), [18]),
            (([17, 3, 11],), [3, 17, 11]),
            (([17, 21, 15],), [21, 17, 15]),
            (([27, None, 22, 5, 25, 7, 9, None, 11],), [7, 5, 9, 25, 11]),
            (([10, None, 24],), [10, 24]),
            (([],), []),
            (([24],), [24]),
            (([19, 11, 22, None, None, 27, 10, None, 26, 25, 18],), [11, 27, 25, 10, 18]),
            (([14, 0, 11, 21, None, 12, 22, 9],), [9, 21, 0, 12, 11, 22]),
            (([4, 8, 17, 12, 14, 5, 2],), [12, 8, 5, 17, 2]),
            (([5, None, 2, None, 4],), [5, 2, 4]),
            (([9, None, 8],), [9, 8]),
            (([22, 4, 10, 18, 19],), [18, 4, 19, 10]),
            (([12, 17, 25, 21, 24, None, 27, 28],), [28, 21, 17, 24, 25, 27]),
            (([10],), [10]),
            (([],), []),
            (([0],), [0]),
            (([3, 17],), [17, 3]),
            (([],), []),
            (([27],), [27]),
            (([4, 12, 19],), [12, 4, 19]),
            (([9, None, 14, 27, 3, 15],), [15, 27, 14, 3]),
            (([0, None, 16],), [0, 16]),
            (([0, 29, 17, 22, None, 4],), [22, 29, 4, 17]),
            (([16, 26, None, 17, 7, 24, 29, 5, 11],), [24, 17, 5, 7, 11]),
            (([15, 16, None, None, 6],), [16, 6])]),
    )

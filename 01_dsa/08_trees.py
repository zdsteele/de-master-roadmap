"""08 Trees  (15 problems)
Theory: recursion = base case + trust the subproblem. DFS (pre/in/post-order, stack/recursion)
vs BFS (queue, level by level). BST invariant: left < node < right for the WHOLE subtree
(not just children); in-order traversal of a BST is sorted. Trie = tree of chars.
TreeNode / build_tree / tree_to_level live in harness.py. Inputs are LeetCode level-order lists.
"""
from typing import List, Optional
from harness import T, run, TreeNode, build_tree, tree_to_level, find_node


def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """Invert Binary Tree — LC 226 · Easy
    Task. Mirror the tree: at every node, swap the left and right children (all the way down).
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. The root of the mirrored tree.
    Example. `[4,2,7,1,3,6,9]` → `[4,7,2,9,6,3,1]`.
    """
    raise NotImplementedError


def max_depth(root: Optional[TreeNode]) -> int:
    """Maximum Depth of Binary Tree — LC 104 · Easy
    Task. Find how deep the tree is: the number of nodes on the longest path from the root down to a
        leaf (a node with no children).
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. The depth as an `int` (`0` for an empty tree).
    Example. `[3,9,20,null,null,15,7]` → `3` (path 3 → 20 → 15).
    """
    raise NotImplementedError


def is_balanced(root: Optional[TreeNode]) -> bool:
    """Balanced Binary Tree — LC 110 · Easy
    Task. A tree is balanced if, at EVERY node, the height of the left subtree and the height of the
        right subtree differ by at most 1.
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. `True` if the tree is balanced, otherwise `False`.
    Example. `[3,9,20,null,null,15,7]` → `True`. `[1,2,2,3,3,null,null,4,4]` → `False` (the left
        side is two levels deeper than the right at the root).
    """
    raise NotImplementedError


def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    """Diameter of Binary Tree — LC 543 · Easy
    Task. The diameter is the length of the longest path between ANY two nodes of the tree, counted
        in edges (steps between nodes). The path does not have to go through the root.
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. The diameter as an `int` (`0` for a single node).
    Example. `[1,2,3,4,5]` → `3` (the path 4 → 2 → 1 → 3 has 3 edges).
    Edge cases. single node → 0; a skewed chain.
    """
    raise NotImplementedError


def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """Same Tree — LC 100 · Easy
    Task. Check whether two trees are identical: the same shape AND the same value at every
        position.
    Input. `p`, `q` — the root nodes of two binary trees (see `.val`, `.left`, `.right`; either may
        be `None`). Examples write each tree as a level-order list with `null` for a missing child.
    Output. `True` if the trees are identical, otherwise `False`.
    Example. `[1,2,3]` and `[1,2,3]` → `True`. `[1,2]` and `[1,null,2]` → `False` (the 2 is on a
        different side).
    """
    raise NotImplementedError


def is_symmetric(root: Optional[TreeNode]) -> bool:
    """Symmetric Tree — LC 101 · Easy
    Task. Check whether the tree is a mirror image of itself around its centre (the left half is the
        reverse of the right half, values included).
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. `True` if the tree is symmetric, otherwise `False`.
    Example. `[1,2,2,3,4,4,3]` → `True`. `[1,2,2,null,3,null,3]` → `False`.
    """
    raise NotImplementedError


def has_path_sum(root: Optional[TreeNode], target_sum: int) -> bool:
    """Path Sum — LC 112 · Easy
    Task. Is there a path that starts at the root, goes down to a LEAF (a node with no children),
        and whose node values add up to `target_sum`?
    Input. `root` — the root node of a binary tree (`.val`, `.left`, `.right`; may be `None`);
        `target_sum` — an integer.
    Output. `True` if such a root-to-leaf path exists, otherwise `False`.
    Example. `[5,4,8,11,null,13,4,7,2,null,null,null,1], target_sum=22` → `True` (5 + 4 + 11 + 2 =
        22).
    """
    raise NotImplementedError


def is_subtree(root: Optional[TreeNode], sub_root: Optional[TreeNode]) -> bool:
    """Subtree of Another Tree — LC 572 · Easy
    Task. Check whether `sub_root`'s tree appears somewhere inside `root`'s tree: some node of
        `root` whose whole subtree (all the way down to the leaves) is identical to `sub_root`.
    Input. `root`, `sub_root` — the root nodes of two binary trees (`.val`, `.left`, `.right`).
    Output. `True` if `root` contains a subtree identical to `sub_root`, otherwise `False`.
    Example. `root=[3,4,5,1,2]`, `sub_root=[4,1,2]` → `True`. If `root` has an extra node `0` under
        the 2, it is `False`: the matching subtree must be identical all the way down.
    """
    raise NotImplementedError


def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """Binary Tree Level Order Traversal — LC 102 · Medium
    Task. List the node values level by level: first the root, then the root's children from left to
        right, then the next level, and so on.
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. A list of lists, one list per level, each in left-to-right order. `[]` for an empty
        tree.
    Example. `[3,9,20,null,null,15,7]` → `[[3],[9,20],[15,7]]`.
    Edge cases. empty → `[]`.
    """
    raise NotImplementedError


def average_of_levels(root: Optional[TreeNode]) -> List[float]:
    """Average of Levels in Binary Tree — LC 637 · Easy
    Task. For each level of the tree (top to bottom), compute the average of the node values on that
        level.
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. A list of floats, one average per level, top to bottom.
    Example. `[3,9,20,15,7]` → `[3.0, 14.5, 11.0]` (level 2 is 9 and 20; their average is 14.5).
    """
    raise NotImplementedError


def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    """Kth Smallest Element in a BST — LC 230 · Medium
    Task. The tree is a binary SEARCH tree (left values are smaller, right values are bigger). Find
        the k-th smallest value in it, counting from 1. (An in-order walk visits the values from
        smallest to largest.)
    Input. `root` — the root of a binary search tree; `k` — which smallest value to return (1 is the
        smallest).
    Output. The k-th smallest value (an `int`).
    Example. `[3,1,4,null,2], k=1` → `1`.
    """
    raise NotImplementedError


def get_minimum_difference(root: Optional[TreeNode]) -> int:
    """Minimum Absolute Difference in BST — LC 530 · Easy
    Task. The tree is a binary SEARCH tree. Find the smallest absolute difference |a − b| between
        the values of any two different nodes.
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. The minimum absolute difference (an `int`).
    Example. `[4,2,6,1,3]` → `1` (for example 2 and 1, or 4 and 3).
    """
    raise NotImplementedError


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """Validate Binary Search Tree — LC 98 · Medium
    Task. Check whether the tree is a valid binary SEARCH tree: for EVERY node, all values in its
        left subtree are smaller than it and all values in its right subtree are bigger (strictly:
        equal values are not allowed). Checking only the direct children is not enough.
    Input. `root` — the root node of a binary tree. Each node has `.val`, `.left` and `.right`
        (`None` when a child is missing); `root` is `None` for an empty tree. The tests build the
        tree for you. (Examples below write a tree as a level-by-level list, top to bottom and left
        to right, where `null` marks a missing child: `[3,9,20,null,null,15,7]` is a root 3 with
        children 9 and 20, and 20 has children 15 and 7.)
    Output. `True` if the tree is a valid BST, otherwise `False`.
    Example. `[2,1,3]` → `True`. `[5,1,4,null,null,3,6]` → `False` (3 is inside the right subtree of
        5 but is smaller than 5).
    """
    raise NotImplementedError


def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """Lowest Common Ancestor of a BST — LC 235 · Medium
    Task. In a binary SEARCH tree, find the lowest node that has both `p` and `q` below it (a node
        counts as below itself).
    Input. `root` — the root of a binary search tree; `p`, `q` — two nodes of that tree (node
        objects, not numbers).
    Output. The lowest common ancestor NODE (the test reads its `.val`).
    Example. BST `[6,2,8,0,4,7,9,null,null,3,5]`: `p=2, q=8` → node `6`. `p=2, q=4` → node `2` (a
        node can be its own ancestor).
    """
    raise NotImplementedError


class Trie:
    """Implement Trie (Prefix Tree) — LC 208 · Medium
    Task. Build a Trie (prefix tree), a structure for storing words that makes prefix lookups fast.
        Methods: `insert(word)` stores a word; `search(word)` says whether exactly that word was
        stored; `starts_with(prefix)` says whether any stored word begins with the prefix.
    Input. Nothing for the class itself. The tests create `Trie()` and call the methods in order
        with a string argument.
    Output. `insert` returns nothing (`None`). `search` and `starts_with` return `True` or `False`.
    Example. `insert("apple")`; `search("apple")` → `True`; `search("app")` → `False` (only a
        prefix); `starts_with("app")` → `True`; `insert("app")`; `search("app")` → `True`.
    """

    def __init__(self) -> None:
        raise NotImplementedError

        raise NotImplementedError
        raise NotImplementedError
        raise NotImplementedError


# ---- wrappers: lists in, lists out ----
def _t(fn, out_tree=False):
    def w(level, *a):
        r = fn(build_tree(level), *a)
        return tree_to_level(r) if out_tree else r
    return w

def _two(fn):
    return lambda a, b: fn(build_tree(a), build_tree(b))

def _lca(level, p, q):
    root = build_tree(level)
    r = lowest_common_ancestor(root, find_node(root, p), find_node(root, q))
    return r.val if r else None

def _trie(ops):
    t, out = Trie(), []
    for name, arg in ops:
        out.append(getattr(t, name)(arg))
    return out

approx_list = lambda a, b: len(a) == len(b) and all(abs(x - y) < 1e-5 for x, y in zip(a, b))
EX = [3,9,20,None,None,15,7]

if __name__ == "__main__":
    run(
        T("invert_tree", _t(invert_tree, True), [(([4,2,7,1,3,6,9],),[4,7,2,9,6,3,1]),(([2,1,3],),[2,3,1]),(([],),[]),(([1],),[1])]),
        T("max_depth", _t(max_depth), [((EX,),3),(([1,None,2],),2),(([],),0),(([1],),1)]),
        T("balanced_tree", _t(is_balanced), [((EX,),True),(([1,2,2,3,3,None,None,4,4],),False),(([],),True),(([1,2,None,3],),False)]),
        T("diameter", _t(diameter_of_binary_tree), [(([1,2,3,4,5],),3),(([1,2],),1),(([1],),0),(([1,None,2,None,3],),2)]),
        T("same_tree", _two(is_same_tree), [(([1,2,3],[1,2,3]),True),(([1,2],[1,None,2]),False),(([1,2,1],[1,1,2]),False),(([],[]),True),(([1],[]),False)]),
        T("symmetric_tree", _t(is_symmetric), [(([1,2,2,3,4,4,3],),True),(([1,2,2,None,3,None,3],),False),(([1],),True),(([1,2,2,None,3,3],),True)]),
        T("path_sum", _t(has_path_sum), [(([5,4,8,11,None,13,4,7,2,None,None,None,1],22),True),(([1,2,3],5),False),(([],0),False),(([1,2],1),False),(([1,2],3),True),(([-2,None,-3],-5),True)]),
        T("subtree_of_another", _two(is_subtree), [(([3,4,5,1,2],[4,1,2]),True),(([3,4,5,1,2,None,None,None,None,0],[4,1,2]),False),(([1],[1]),True),(([1,1],[1]),True)]),
        T("level_order", _t(level_order), [((EX,),[[3],[9,20],[15,7]]),(([1],),[[1]]),(([],),[])]),
        T("average_of_levels", _t(average_of_levels), [((EX,),[3.0,14.5,11.0]),(([3,9,20,15,7],),[3.0,14.5,11.0])], cmp=approx_list),
        T("kth_smallest_bst", _t(kth_smallest), [(([3,1,4,None,2],1),1),(([5,3,6,2,4,None,None,1],3),3),(([1],1),1),(([5,3,6,2,4,None,None,1],6),6)]),
        T("min_abs_diff_bst", _t(get_minimum_difference), [(([4,2,6,1,3],),1),(([1,0,48,None,None,12,49],),1),(([1,None,3,2],),1)]),
        T("validate_bst", _t(is_valid_bst), [(([2,1,3],),True),(([5,1,4,None,None,3,6],),False),(([2,2,2],),False),(([5,4,6,None,None,3,7],),False),(([1],),True),(([-2147483648],),True)]),
        T("lca_bst", _lca, [(([6,2,8,0,4,7,9,None,None,3,5],2,8),6),(([6,2,8,0,4,7,9,None,None,3,5],2,4),2),(([2,1],2,1),2),(([6,2,8,0,4,7,9,None,None,3,5],3,5),4)]),
        T("trie", _trie, [(([("insert","apple"),("search","apple"),("search","app"),("starts_with","app"),("insert","app"),("search","app")],),[None,True,False,True,None,True]),
                           (([("search","a"),("starts_with","a"),("insert","a"),("search","a")],),[False,False,None,True])]),
    )

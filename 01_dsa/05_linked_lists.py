"""05 Linked Lists  (8 problems)
Theory: singly vs doubly linked; O(1) insert/delete given the node, O(n) access.
Tricks: dummy head (removes head special-cases), slow/fast pointers (middle, cycle),
reverse by re-pointing prev/cur/next.  ListNode / build_list / to_list live in harness.py.
"""
from typing import Optional
from harness import T, fuzz, run, ListNode, build_list, to_list
from math import gcd  # handy for insert_gcd


def delete_duplicates(head: Optional[ListNode]) -> Optional[ListNode]:
    """Remove Duplicates from Sorted List — LC 83 · Easy
    Task. The linked list is sorted. Remove nodes so that every value appears only once.
    Input. `head` — the first node of a singly linked list. Each node has `.val` (its number) and
        `.next` (the next node, or `None` at the end). `head` is `None` for an empty list. The tests
        build the list for you.
    Output. The head node of the list after removing the duplicates.
    Example. `1→1→2→3→3` → `1→2→3`.
    Edge cases. empty list; all equal (`1→1→1` → `1`).
    """
    raise NotImplementedError


def insert_greatest_common_divisors(head: Optional[ListNode]) -> Optional[ListNode]:
    """Insert Greatest Common Divisors in Linked List — LC 2807 · Medium
    Task. Between every two neighbouring nodes, insert a new node whose value is the greatest common
        divisor (GCD) of those two neighbours' values. (Python has `math.gcd`.)
    Input. `head` — the first node of a singly linked list. Each node has `.val` (its number) and
        `.next` (the next node, or `None` at the end). `head` is `None` for an empty list. The tests
        build the list for you.
    Output. The head node of the longer list.
    Example. `18→6→10→3` → `18→6→6→2→10→1→3` (gcd(18,6)=6, gcd(6,10)=2, gcd(10,3)=1).
    Edge cases. single node → unchanged.
    """
    raise NotImplementedError


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """Reverse Linked List — LC 206 · Easy
    Task. Reverse the linked list: the last node becomes the first, and every `.next` arrow points
        the other way.
    Input. `head` — the first node of a singly linked list. Each node has `.val` (its number) and
        `.next` (the next node, or `None` at the end). `head` is `None` for an empty list. The tests
        build the list for you.
    Output. The head of the reversed list (the old last node).
    Example. `1→2→3→4→5` → `5→4→3→2→1`.
    Edge cases. empty; one node.
    """
    raise NotImplementedError


def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    """Merge Two Sorted Lists — LC 21 · Easy
    Task. Both lists are sorted. Join them into ONE sorted list by relinking the existing nodes.
    Input. `l1`, `l2` — the head nodes of two sorted singly linked lists (either may be `None`).
    Output. The head of the merged sorted list.
    Example. `1→2→4` and `1→3→4` → `1→1→2→3→4→4`.
    Edge cases. one or both empty.
    """
    raise NotImplementedError


def has_cycle(head: Optional[ListNode]) -> bool:
    """Linked List Cycle — LC 141 · Easy
    Task. Decide whether the list has a cycle, meaning that following `.next` from the head
        eventually leads back to a node you have already visited (so you would loop forever).
    Input. `head` — the first node of a singly linked list. Each node has `.val` (its number) and
        `.next` (the next node, or `None` at the end). `head` is `None` for an empty list. The tests
        build the list for you.
    Output. `True` if there is a cycle, otherwise `False`.
    Example. `3→2→0→-4` where the last node points back to the second node (`2`) → `True`. `1→2→3`
        ending in `None` → `False`.
    Edge cases. empty; one node pointing to itself.
    """
    raise NotImplementedError


def middle_node(head: Optional[ListNode]) -> Optional[ListNode]:
    """Middle of the Linked List — LC 876 · Easy
    Task. Find the middle node of the list. If the list has an even number of nodes there are two
        middles; return the SECOND one.
    Input. `head` — the first node of a singly linked list. Each node has `.val` (its number) and
        `.next` (the next node, or `None` at the end). `head` is `None` for an empty list. The tests
        build the list for you.
    Output. The middle node itself (the test reads the list from that node to the end).
    Example. `1→2→3→4→5` → the node `3` (so the list `3→4→5`). `1→2→3→4→5→6` → the node `4`
        (`4→5→6`).
    """
    raise NotImplementedError


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """Remove Nth Node From End of List — LC 19 · Medium
    Task. Delete the n-th node counting from the END of the list (n=1 is the last node). Try to do
        it in a single pass.
    Input. `head` — the first node of a singly linked list (see `.val` / `.next`); `n` — which node
        from the end to remove (1 ≤ n ≤ length).
    Output. The head of the list after the removal (it changes if you remove the first node; `None`
        if the list becomes empty).
    Example. `1→2→3→4→5` with `n=2` → `1→2→3→5` (the second from the end, `4`, is removed).
    Edge cases. removing the head (`[1,2]`, n=2 → `[2]`); single node (`[1]`, n=1 → `[]`) — the
        dummy handles both.
    """
    raise NotImplementedError


class RNode:
    def __init__(self, x, next=None, random=None):
        self.val, self.next, self.random = x, next, random


def copy_random_list(head: Optional["RNode"]) -> Optional["RNode"]:
    """Copy List with Random Pointer — LC 138 · Medium
    Task. Each node has the usual `.next`, plus a `.random` pointer that points to ANY node in the
        list (or is `None`). Make a deep copy: a brand-new list of brand-new nodes with the same
        values and the same shape (each copy's `.next` and `.random` point to other COPIES, never to
        the original nodes).
    Input. `head` — the first node of the original list; nodes are `RNode` objects with `.val`,
        `.next`, `.random` (`None` for an empty list).
    Output. The head of the copied list. The test fails with "SHARED NODES WITH ORIGINAL" if any
        returned node, or any `.random` it holds, is an original node.
    Example. Written as `[value, index of the random target]` per node:
        `[[7,null],[13,0],[11,4],[10,2],[1,0]]` — node 2 (value 13) has its random pointer to node 0
        (value 7). The copy must have exactly the same values and pointer structure.
    """
    raise NotImplementedError


# ---- wrappers ----
def _w1(fn):
    return lambda vals, *a: to_list(fn(build_list(vals), *a))

def _w2(l1, l2):
    return to_list(merge_two_lists(build_list(l1), build_list(l2)))

def _cyc(vals, pos):
    return has_cycle(build_list(vals, pos))

def _mid(vals):
    return to_list(middle_node(build_list(vals)))

def _copy(pairs):
    """pairs = [[val, random_index or None], ...]  -> serialised copy, or error if nodes are shared."""
    nodes = [RNode(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = nodes[r] if r is not None else None
    idx = {id(n): i for i, n in enumerate(nodes)}
    new = copy_random_list(nodes[0] if nodes else None)
    out, cur = [], new
    while cur:
        if id(cur) in idx or (cur.random is not None and id(cur.random) in idx):
            return "SHARED NODES WITH ORIGINAL"
        out.append(cur)
        cur = cur.next
    pos = {id(n): i for i, n in enumerate(out)}
    return [[n.val, pos.get(id(n.random))] for n in out]


# ---- fuzz: slow, obviously-correct references on plain Python lists + generators of random inputs ----
def _vals(rng, lo=0, hi=8, v=9):
    return [rng.randint(-v, v) for _ in range(rng.randint(lo, hi))]

def _dd_ref(vals):
    return [v for i, v in enumerate(vals) if i == 0 or v != vals[i - 1]]
def _dd_gen(rng):
    return (sorted(_vals(rng, 0, 10, 4)),)                    # small value range -> plenty of repeats

def _gcd_ref(vals):
    out = []
    for i, v in enumerate(vals):
        out.append(v)
        if i + 1 < len(vals):
            out.append(gcd(v, vals[i + 1]))
    return out
def _gcd_gen(rng):
    return ([rng.randint(1, 60) for _ in range(rng.randint(0, 8))],)

def _rev_ref(vals):
    return vals[::-1]
def _rev_gen(rng):
    return (_vals(rng),)

def _merge_ref(a, b):
    return sorted(a + b)
def _merge_gen(rng):
    return (sorted(_vals(rng, 0, 7)), sorted(_vals(rng, 0, 7)))

def _cyc_ref(vals, pos):
    return pos >= 0                                            # the generator only gives a cycle position for a non-empty list
def _cyc_gen(rng):
    vals = _vals(rng, 0, 8)
    return (vals, rng.randrange(len(vals)) if vals and rng.random() < 0.5 else -1)

def _mid_ref(vals):
    return vals[len(vals) // 2:]                               # the second middle when the length is even
def _mid_gen(rng):
    return (_vals(rng, 1, 9),)

def _rm_ref(vals, n):
    i = len(vals) - n
    return vals[:i] + vals[i + 1:]
def _rm_gen(rng):
    vals = _vals(rng, 1, 9)
    return (vals, rng.randint(1, len(vals)))

def _copy_ref(pairs):
    return pairs                                               # a deep copy has the same values and the same random pointers
def _copy_gen(rng):
    n = rng.randint(0, 7)
    return ([[rng.randint(-5, 5), rng.randrange(n) if rng.random() < 0.7 else None] for _ in range(n)],)


if __name__ == "__main__":
    run(
        T("remove_dupes_sorted_list", _w1(delete_duplicates), [(([1,1,2],),[1,2]),(([1,1,2,3,3],),[1,2,3]),(([],),[]),(([1,1,1],),[1])] + fuzz(_dd_ref, _dd_gen)),
        T("insert_gcd", _w1(insert_greatest_common_divisors), [(([18,6,10,3],),[18,6,6,2,10,1,3]),(([7],),[7]),(([2,4],),[2,2,4])] + fuzz(_gcd_ref, _gcd_gen)),
        T("reverse_list", _w1(reverse_list), [(([1,2,3,4,5],),[5,4,3,2,1]),(([1,2],),[2,1]),(([],),[]),(([9],),[9])] + fuzz(_rev_ref, _rev_gen)),
        T("merge_two_lists", _w2, [(([1,2,4],[1,3,4]),[1,1,2,3,4,4]),(([],[]),[]),(([],[0]),[0]),(([5],[1,2]),[1,2,5])] + fuzz(_merge_ref, _merge_gen)),
        T("linked_list_cycle", _cyc, [(([3,2,0,-4],1),True),(([1,2],0),True),(([1],-1),False),(([1,2,3],-1),False),(([],-1),False),(([1],0),True)] + fuzz(_cyc_ref, _cyc_gen)),
        T("middle_of_list", _mid, [(([1,2,3,4,5],),[3,4,5]),(([1,2,3,4,5,6],),[4,5,6]),(([1],),[1])] + fuzz(_mid_ref, _mid_gen)),
        T("remove_nth_from_end", _w1(remove_nth_from_end), [(([1,2,3,4,5],2),[1,2,3,5]),(([1],1),[]),(([1,2],1),[1]),(([1,2],2),[2])] + fuzz(_rm_ref, _rm_gen)),
        T("copy_random_list", _copy, [(([[7,None],[13,0],[11,4],[10,2],[1,0]],),[[7,None],[13,0],[11,4],[10,2],[1,0]]),(([[1,1],[2,1]],),[[1,1],[2,1]]),(([[3,None],[3,0],[3,None]],),[[3,None],[3,0],[3,None]])] + fuzz(_copy_ref, _copy_gen)),
    )

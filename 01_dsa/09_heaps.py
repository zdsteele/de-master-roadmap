"""09 Heaps & Priority Queues  (5 problems)
Theory: binary heap in an array; push/pop O(log n), peek O(1), heapify O(n).
Python heapq is a MIN-heap: negate values for a max-heap. "Top K" => keep a size-K heap
(O(n log k)). Tuples compare element-wise: (priority, tiebreak, payload).
"""
from typing import List, Optional
import heapq  # noqa: F401
from harness import T, run, build_list, to_list, ListNode
from collections import Counter


def last_stone_weight(stones: List[int]) -> int:
    """Last Stone Weight — LC 1046 · Easy
    Task. Each turn, take the two HEAVIEST stones and smash them together. If they weigh the same,
        both disappear. Otherwise the lighter one disappears and the heavier one shrinks by the
        lighter one's weight. Repeat until at most one stone is left.
    Input. `stones` — a list of positive integers (the weights).
    Output. The weight of the last remaining stone (an `int`), or `0` if no stone is left.
    Example. `[2,7,4,1,8,1]` → `1` (8 and 7 → 1; 4 and 2 → 2; 2 and 1 → 1; 1 and 1 → gone; one stone
        of weight 1 remains).
    Edge cases. one stone; `[2,2]` → 0.
    """
    raise NotImplementedError


def find_kth_largest(nums: List[int], k: int) -> int:
    """Kth Largest Element in an Array — LC 215 · Medium
    Task. Find the k-th largest number if the list were sorted from biggest to smallest. Duplicates
        count separately (in `[5,5,4]` the 2nd largest is 5).
    Input. `nums` — a list of integers; `k` — which largest (1 = the biggest).
    Output. The k-th largest value (an `int`).
    Example. `[3,2,1,5,6,4], k=2` → `5`. `[3,2,3,1,2,4,5,5,6], k=4` → `4`.
    """
    raise NotImplementedError


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """Top K Frequent Elements — LC 347 · Medium
    Task. Find the `k` values that appear most often in the list.
    Input. `nums` — a list of integers; `k` — how many values to return.
    Output. A list of the `k` most frequent values, in any order. The answer is guaranteed to be
        unambiguous (no ties at the cut-off).
    Example. `nums=[1,1,1,2,2,3], k=2` → `[1,2]` (1 appears 3 times, 2 appears twice).
    """
    raise NotImplementedError


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    """K Closest Points to Origin — LC 973 · Medium
    Task. Each point is `[x, y]`. Find the `k` points closest to the origin (0, 0) using normal
        straight-line distance. (You can compare x² + y² and skip the square root.)
    Input. `points` — a list of `[x, y]` pairs; `k` — how many points to return.
    Output. A list of the `k` closest points, in any order.
    Example. `points=[[1,3],[-2,2]], k=1` → `[[-2,2]]` (its distance √8 is smaller than √10).
    """
    raise NotImplementedError


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """Merge K Sorted Lists — LC 23 · Hard
    Task. You are given several sorted linked lists. Merge them all into ONE sorted linked list.
    Input. `lists` — a list of head nodes, one per sorted linked list (each node has `.val` and
        `.next`; an entry can be `None` for an empty list, and `lists` itself can be empty). The
        tests build the lists for you.
    Output. The head node of the merged sorted list (`None` if everything was empty).
    Example. `[[1,4,5],[1,3,4],[2,6]]` → `1→1→2→3→4→4→5→6`.
    Edge cases. empty list of lists; lists containing empty lists.
    """
    raise NotImplementedError


def _mk(lists):
    return to_list(merge_k_lists([build_list(l) for l in lists]))

pts = lambda a, b: sorted(map(tuple, a)) == sorted(map(tuple, b))
same = lambda a, b: sorted(a) == sorted(b)

if __name__ == "__main__":
    run(
        T("last_stone_weight", last_stone_weight, [(([2,7,4,1,8,1],),1),(([1],),1),(([2,2],),0),(([3,7,2],),2)]),
        T("kth_largest", find_kth_largest, [(([3,2,1,5,6,4],2),5),(([3,2,3,1,2,4,5,5,6],4),4),(([1],1),1),(([2,1],2),1)]),
        T("top_k_frequent", top_k_frequent, [(([1,1,1,2,2,3],2),[1,2]),(([1],1),[1]),(([4,4,4,5,5,6,6,6,6],2),[6,4])], cmp=same),
        T("k_closest_points", k_closest, [(([[1,3],[-2,2]],1),[[-2,2]]),(([[3,3],[5,-1],[-2,4]],2),[[3,3],[-2,4]]),(([[0,1],[1,0]],2),[[0,1],[1,0]])], cmp=pts),
        T("merge_k_sorted_lists", _mk, [(([[1,4,5],[1,3,4],[2,6]],),[1,1,2,3,4,4,5,6]),(([],),[]),(([[]],),[]),(([[],[1]],),[1]),(([[5],[1],[3]],),[1,3,5])]),
    )

"""18 Extra Stacks and Queues  (8 problems)
From a public 150-question interview list: the ones the earlier files did not have.
"""
from typing import List
from harness import run, T


def next_greater_element(nums1: List[int], nums2: List[int]) -> List[int]:
    """Next Greater Element I — LC 496 · Easy
    Task. nums1 is a subset of nums2 (all values distinct). For each x in nums1, give the first
        larger value to the right of x in nums2, or -1.
    Input. `nums1` and `nums2`, lists of distinct integers.
    Output. A list with one answer for each item of `nums1`, in the same order.
    Example. [4,1,2], [1,3,4,2] → [-1,3,-1]
    """
    raise NotImplementedError


class MyQueue:
    """Implement Queue using Stacks — LC 232 · Easy
    Task. Build a first-in-first-out queue using only stacks (lists with append and pop). Methods:
        push(x), pop() returns the front, peek(), empty(). pop and peek are only called when not
        empty.
    Input. No setup values. The test calls the methods one after another.
    Output. `pop` and `peek` return a value, `empty` returns `True` or `False`, `push` returns
        nothing.
    Example. push(1), push(2), peek() → 1, pop() → 1, empty() → False
    """

    def __init__(self) -> None:
        raise NotImplementedError

    def push(self, x: int) -> None:
        raise NotImplementedError

    def pop(self) -> int:
        raise NotImplementedError

    def peek(self) -> int:
        raise NotImplementedError

    def empty(self) -> bool:
        raise NotImplementedError


class MyStack:
    """Implement Stack using Queues — LC 225 · Easy
    Task. Build a last-in-first-out stack using only queues (deque with append and popleft).
        Methods: push(x), pop() returns the top, top(), empty().
    Input. No setup values. The test calls the methods one after another.
    Output. `pop` and `top` return a value, `empty` returns `True` or `False`, `push` returns
        nothing.
    Example. push(1), push(2), top() → 2, pop() → 2, empty() → False
    """

    def __init__(self) -> None:
        raise NotImplementedError

    def push(self, x: int) -> None:
        raise NotImplementedError

    def pop(self) -> int:
        raise NotImplementedError

    def top(self) -> int:
        raise NotImplementedError

    def empty(self) -> bool:
        raise NotImplementedError


def find_celebrity(mat: List[List[int]]) -> int:
    """The Celebrity Problem · Medium
    Task. mat[i][j] = 1 means person i knows person j (the diagonal is 0). A celebrity is known by
        everyone else and knows nobody. Return their index or -1. Target O(n).
    Input. `mat`, a square grid of 0s and 1s, one row and column per person.
    Output. A person's index (counting from 0), or `-1`.
    Example. [[0,1,0],[0,0,0],[0,1,0]] → 1
    """
    raise NotImplementedError


def stock_span(prices: List[int]) -> List[int]:
    """Stock Span · Medium
    Task. For each day, count the consecutive days ending today (today included) with a price <=
        today's. Target O(n).
    Input. `prices`, a list of prices, one per day, oldest first.
    Output. A list with one count per day.
    Example. [100,80,60,70,60,75,85] → [1,1,1,2,1,4,6]
    """
    raise NotImplementedError


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """Sliding Window Maximum — LC 239 · Hard
    Task. Return the largest value in every window of k neighbouring numbers, left to right. Target
        O(n).
    Input. `nums`, a list of integers; `k`, the window size.
    Output. A list with one maximum per window.
    Example. [1,3,-1,-3,5,3,6,7], 3 → [3,3,5,5,6,7]
    """
    raise NotImplementedError


def first_non_repeating(s: str) -> str:
    """First Non-Repeating Character in a Stream · Medium
    Task. After each new character, record the first character so far that has appeared exactly
        once, or '#'. Return them joined as a string.
    Input. `s`, characters in the order they arrive.
    Output. A string with one character (or `#`) for each character of `s`.
    Example. 'aabc' → 'a#bb'
    """
    raise NotImplementedError


class LRUCache:
    """LRU Cache — LC 146 · Medium
    Task. A cache with a fixed capacity. get(key) returns the value or -1. put(key, value) adds or
        updates; when over capacity, drop the least recently used key (get and put both count as
        use). Both must be O(1).
    Input. `capacity`, the most keys the cache may hold. The test then calls `get` and `put` with
        integers.
    Output. `get` returns the value or `-1`; `put` returns nothing.
    Example. capacity 2: put(1,1), put(2,2), get(1) → 1, put(3,3), get(2) → -1
    """

    def __init__(self, capacity: int) -> None:
        raise NotImplementedError

    def get(self, key: int) -> int:
        raise NotImplementedError

    def put(self, key: int, value: int) -> None:
        raise NotImplementedError


# ---------------------------------------------------------------- tests (the expected answers are written out, so nothing here solves a problem)
def _ops(cls):
    def play(ops):
        obj = cls()
        return [getattr(obj, op[0])(*op[1:]) for op in ops]
    return play


def _lru_ops(cls):
    def play(capacity, ops):
        obj = cls(capacity)
        return [getattr(obj, op[0])(*op[1:]) for op in ops]
    return play


if __name__ == "__main__":
    run(
        T("next_greater_element", next_greater_element, [
            (([4, 1, 2], [1, 3, 4, 2]), [-1, 3, -1]),
            (([2, 4], [1, 2, 3, 4]), [3, -1]),
            (([4, 3, 12, 5, 1], [4, 12, 1, 2, 3, 5]), [12, 5, -1, -1, 2]),
            (([13, 2, 19, 15, 7], [13, 2, 7, 18, 19, 0, 15]), [18, 7, -1, -1, 18]),
            (([1, 9, 19, 7, 2], [1, 7, 19, 4, 9, 6, 2]), [7, -1, -1, 19, -1]),
            (([3], [11, 3, 17, 2]), [17]),
            (([14, 17, 16], [17, 13, 10, 14, 16, 5, 4, 3]), [16, -1, -1]),
            (([16, 9, 10, 15, 14], [16, 15, 10, 14, 9]), [-1, -1, 14, -1, -1]),
            (([2, 13, 12, 1, 15], [4, 15, 13, 1, 2, 12]), [12, -1, -1, 2, -1]),
            (([18, 7], [18, 14, 2, 17, 8, 7, 11, 10]), [-1, 11]),
            (([12], [18, 14, 9, 12, 11]), [-1]),
            (([3, 12, 1], [5, 3, 15, 1, 6, 12]), [15, -1, 6]),
            (([4, 14], [15, 2, 5, 14, 12, 8, 4]), [-1, -1]),
            (([11], [13, 11, 12, 7, 4]), [12]),
            (([0, 7], [7, 19, 0]), [-1, 19]),
            (([11, 4, 9, 13, 0], [9, 0, 4, 13, 11]), [-1, 13, 13, -1, 4]),
            (([19], [12, 19, 18, 3, 15, 10, 6]), [-1]),
            (([6], [6, 14]), [14]),
            (([3], [19, 1, 3, 0, 4, 8]), [4]),
            (([2], [2]), [-1]),
            (([8, 18], [8, 11, 18]), [11, -1]),
            (([2, 9, 17, 15, 14, 1], [14, 15, 18, 9, 2, 17, 1, 11]), [17, 17, -1, 18, 15, 11]),
            (([10], [4, 17, 0, 16, 9, 10]), [-1]),
            (([7, 5, 18, 16, 11], [16, 11, 5, 18, 7]), [-1, 18, -1, 18, 18]),
            (([6, 16, 12, 7], [12, 7, 6, 16]), [16, -1, 16, 16]),
            (([6, 15, 11], [15, 8, 6, 11, 14]), [11, -1, 14]),
            (([15], [7, 15]), [-1]),
            (([15], [15, 0, 19, 11]), [19]),
            (([13, 12, 1, 6, 5, 10], [6, 15, 5, 13, 10, 1, 12]), [-1, -1, 12, 15, 13, 12]),
            (([0, 4, 19], [4, 0, 19]), [19, 19, -1]),
            (([15, 4, 17, 19, 0, 18], [4, 17, 18, 19, 0, 15]), [-1, 17, 18, -1, 15, 19]),
            (([8], [8]), [-1])]),
        T("my_queue", _ops(MyQueue), [
            (([('push', 1), ('push', 2), ('peek',), ('pop',), ('empty',)],), [None, None, 1, 1, False]),
            (([('empty',)],), [True]),
            (([('push', 6), ('push', 1), ('empty',), ('push', 5), ('empty',), ('push', 8)],), [None, None, False, None, False, None]),
            (([('push', 1), ('peek',), ('peek',), ('push', 3)],), [None, 1, 1, None]),
            (([('empty',), ('push', 0)],), [True, None]),
            (([('push', 3), ('empty',), ('push', 9), ('empty',), ('peek',), ('push', 3), ('push', 8), ('push', 4), ('peek',), ('push', 8)],), [None, False, None, False, 3, None, None, None, 3, None]),
            (([('empty',), ('push', 8)],), [True, None]),
            (([('push', 9), ('empty',), ('push', 5)],), [None, False, None]),
            (([('empty',), ('push', 9)],), [True, None]),
            (([('empty',)],), [True]),
            (([('push', 8), ('peek',), ('pop',), ('push', 9)],), [None, 8, 8, None]),
            (([('push', 4), ('push', 2), ('push', 1), ('empty',), ('pop',), ('empty',), ('peek',), ('pop',)],), [None, None, None, False, 4, False, 2, 2]),
            (([('push', 9), ('push', 1), ('empty',), ('peek',), ('push', 5), ('push', 7), ('peek',), ('push', 1)],), [None, None, False, 9, None, None, 9, None]),
            (([('empty',), ('push', 5), ('pop',), ('empty',), ('push', 9), ('peek',), ('push', 1), ('pop',), ('peek',)],), [True, None, 5, True, None, 9, None, 9, 1]),
            (([('push', 4), ('empty',)],), [None, False]),
            (([('push', 6), ('pop',), ('push', 7), ('pop',), ('push', 9), ('push', 7), ('push', 3), ('pop',)],), [None, 6, None, 7, None, None, None, 9]),
            (([('push', 6), ('peek',), ('peek',)],), [None, 6, 6]),
            (([('push', 7), ('peek',)],), [None, 7]),
            (([('push', 2), ('peek',), ('empty',), ('pop',), ('push', 5), ('peek',), ('push', 2), ('push', 2), ('push', 3)],), [None, 2, False, 2, None, 5, None, None, None]),
            (([('push', 7), ('empty',), ('push', 4), ('pop',)],), [None, False, None, 7]),
            (([('push', 6)],), [None]),
            (([('push', 9), ('empty',), ('pop',), ('push', 8), ('empty',), ('push', 7), ('empty',), ('peek',), ('peek',)],), [None, False, 9, None, False, None, False, 8, 8]),
            (([('push', 1), ('peek',), ('peek',), ('push', 3), ('push', 3), ('peek',), ('push', 1)],), [None, 1, 1, None, None, 1, None]),
            (([('empty',), ('push', 1), ('push', 9), ('push', 8), ('push', 5), ('empty',)],), [True, None, None, None, None, False]),
            (([('push', 3)],), [None]),
            (([('push', 2), ('pop',), ('push', 9), ('pop',), ('push', 1), ('push', 7), ('peek',), ('peek',), ('peek',), ('pop',)],), [None, 2, None, 9, None, None, 1, 1, 1, 1]),
            (([('push', 1), ('pop',)],), [None, 1]),
            (([('push', 2), ('empty',), ('push', 3), ('empty',), ('pop',)],), [None, False, None, False, 2]),
            (([('empty',), ('push', 8), ('pop',)],), [True, None, 8]),
            (([('push', 8), ('pop',)],), [None, 8]),
            (([('push', 3), ('empty',), ('empty',)],), [None, False, False]),
            (([('push', 3), ('empty',), ('push', 3), ('peek',), ('push', 3), ('empty',), ('peek',), ('pop',), ('push', 0)],), [None, False, None, 3, None, False, 3, 3, None])]),
        T("my_stack", _ops(MyStack), [
            (([('push', 1), ('push', 2), ('top',), ('pop',), ('empty',)],), [None, None, 2, 2, False]),
            (([('empty',)],), [True]),
            (([('push', 6), ('push', 1), ('empty',), ('push', 5), ('empty',), ('push', 8)],), [None, None, False, None, False, None]),
            (([('push', 1), ('top',), ('top',), ('push', 3)],), [None, 1, 1, None]),
            (([('empty',), ('push', 0)],), [True, None]),
            (([('push', 3), ('empty',), ('push', 9), ('empty',), ('top',), ('push', 3), ('push', 8), ('push', 4), ('top',), ('push', 8)],), [None, False, None, False, 9, None, None, None, 4, None]),
            (([('empty',), ('push', 8)],), [True, None]),
            (([('push', 9), ('empty',), ('push', 5)],), [None, False, None]),
            (([('empty',), ('push', 9)],), [True, None]),
            (([('empty',)],), [True]),
            (([('push', 8), ('top',), ('pop',), ('push', 9)],), [None, 8, 8, None]),
            (([('push', 4), ('push', 2), ('push', 1), ('empty',), ('pop',), ('empty',), ('top',), ('pop',)],), [None, None, None, False, 1, False, 2, 2]),
            (([('push', 9), ('push', 1), ('empty',), ('top',), ('push', 5), ('push', 7), ('top',), ('push', 1)],), [None, None, False, 1, None, None, 7, None]),
            (([('empty',), ('push', 5), ('pop',), ('empty',), ('push', 9), ('top',), ('push', 1), ('pop',), ('top',)],), [True, None, 5, True, None, 9, None, 1, 9]),
            (([('push', 4), ('empty',)],), [None, False]),
            (([('push', 6), ('pop',), ('push', 7), ('pop',), ('push', 9), ('push', 7), ('push', 3), ('pop',)],), [None, 6, None, 7, None, None, None, 3]),
            (([('push', 6), ('top',), ('top',)],), [None, 6, 6]),
            (([('push', 7), ('top',)],), [None, 7]),
            (([('push', 2), ('top',), ('empty',), ('pop',), ('push', 5), ('top',), ('push', 2), ('push', 2), ('push', 3)],), [None, 2, False, 2, None, 5, None, None, None]),
            (([('push', 7), ('empty',), ('push', 4), ('pop',)],), [None, False, None, 4]),
            (([('push', 6)],), [None]),
            (([('push', 9), ('empty',), ('pop',), ('push', 8), ('empty',), ('push', 7), ('empty',), ('top',), ('top',)],), [None, False, 9, None, False, None, False, 7, 7]),
            (([('push', 1), ('top',), ('top',), ('push', 3), ('push', 3), ('top',), ('push', 1)],), [None, 1, 1, None, None, 3, None]),
            (([('empty',), ('push', 1), ('push', 9), ('push', 8), ('push', 5), ('empty',)],), [True, None, None, None, None, False]),
            (([('push', 3)],), [None]),
            (([('push', 2), ('pop',), ('push', 9), ('pop',), ('push', 1), ('push', 7), ('top',), ('top',), ('top',), ('pop',)],), [None, 2, None, 9, None, None, 7, 7, 7, 7]),
            (([('push', 1), ('pop',)],), [None, 1]),
            (([('push', 2), ('empty',), ('push', 3), ('empty',), ('pop',)],), [None, False, None, False, 3]),
            (([('empty',), ('push', 8), ('pop',)],), [True, None, 8]),
            (([('push', 8), ('pop',)],), [None, 8]),
            (([('push', 3), ('empty',), ('empty',)],), [None, False, False]),
            (([('push', 3), ('empty',), ('push', 3), ('top',), ('push', 3), ('empty',), ('top',), ('pop',), ('push', 0)],), [None, False, None, 3, None, False, 3, 3, None])]),
        T("find_celebrity", find_celebrity, [
            (([[0, 1, 0], [0, 0, 0], [0, 1, 0]],), 1),
            (([[0, 1], [1, 0]],), -1),
            (([[0]],), 0),
            (([[0, 0, 1], [1, 0, 0], [1, 0, 0]],), -1),
            (([[0, 0], [1, 0]],), 0),
            (([[0, 0, 0, 0, 0], [1, 0, 0, 0, 1], [1, 1, 0, 0, 1], [1, 1, 1, 0, 0], [1, 0, 0, 1, 0]],), 0),
            (([[0, 1, 1, 1, 1], [1, 0, 0, 1, 1], [0, 0, 0, 1, 0], [0, 0, 0, 0, 0], [0, 1, 1, 1, 0]],), 3),
            (([[0, 0, 0, 0], [1, 0, 0, 1], [1, 0, 0, 0], [1, 0, 0, 0]],), 0),
            (([[0]],), 0),
            (([[0, 1, 0], [0, 0, 0], [1, 1, 0]],), 1),
            (([[0, 1, 1], [0, 0, 0], [1, 1, 0]],), 1),
            (([[0]],), 0),
            (([[0, 1, 1, 1, 1], [0, 0, 0, 0, 1], [1, 1, 0, 1, 1], [1, 0, 1, 0, 1], [0, 0, 0, 0, 0]],), 4),
            (([[0, 0, 0, 1, 0], [0, 0, 0, 0, 1], [1, 1, 0, 1, 1], [0, 1, 1, 0, 0], [1, 0, 0, 0, 0]],), -1),
            (([[0]],), 0),
            (([[0, 1, 0, 0, 0], [1, 0, 1, 1, 0], [1, 1, 0, 1, 0], [0, 1, 0, 0, 0], [1, 0, 1, 0, 0]],), -1),
            (([[0, 1, 0, 1, 0], [0, 0, 0, 1, 1], [0, 0, 0, 0, 0], [0, 0, 1, 0, 1], [1, 0, 1, 1, 0]],), -1),
            (([[0]],), 0),
            (([[0, 1, 0, 0], [1, 0, 0, 0], [0, 1, 0, 1], [1, 1, 1, 0]],), -1),
            (([[0, 1, 1, 0, 0], [0, 0, 0, 0, 0], [0, 1, 0, 1, 0], [1, 1, 0, 0, 1], [1, 1, 0, 1, 0]],), 1),
            (([[0, 0, 0, 1, 1], [0, 0, 0, 1, 1], [1, 1, 0, 0, 1], [0, 0, 1, 0, 1], [0, 0, 0, 0, 0]],), 4),
            (([[0, 1, 1], [1, 0, 1], [0, 0, 0]],), 2),
            (([[0, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 1, 0, 0]],), 0),
            (([[0, 0, 0], [1, 0, 0], [1, 1, 0]],), 0),
            (([[0]],), 0),
            (([[0]],), 0),
            (([[0, 1, 0], [1, 0, 0], [0, 0, 0]],), -1),
            (([[0, 0, 1], [1, 0, 1], [0, 0, 0]],), 2),
            (([[0, 0], [1, 0]],), 0),
            (([[0, 1], [0, 0]],), 1),
            (([[0, 0], [1, 0]],), 0),
            (([[0, 0, 0, 0], [1, 0, 0, 0], [1, 1, 0, 1], [1, 1, 1, 0]],), 0),
            (([[0, 1, 0, 1], [1, 0, 0, 1], [0, 1, 0, 1], [0, 0, 0, 0]],), 3)]),
        T("stock_span", stock_span, [
            (([100, 80, 60, 70, 60, 75, 85],), [1, 1, 1, 2, 1, 4, 6]),
            (([10, 10, 10],), [1, 2, 3]),
            (([3, 7, 1, 2, 9, 2],), [1, 2, 1, 2, 5, 1]),
            (([1, 9, 4, 1, 2, 7],), [1, 2, 1, 1, 2, 4]),
            (([2, 4, 2, 9, 7, 1, 2],), [1, 2, 1, 4, 1, 1, 2]),
            (([1, 7, 1, 4],), [1, 2, 1, 2]),
            (([9],), [1]),
            (([5, 7, 3],), [1, 2, 1]),
            (([2, 5, 9, 3, 2, 4, 6, 2, 9],), [1, 2, 3, 1, 1, 3, 4, 1, 9]),
            (([1, 4],), [1, 2]),
            (([9, 7, 6, 8, 8, 6, 5, 4],), [1, 1, 1, 3, 4, 1, 1, 1]),
            (([4, 2, 5],), [1, 1, 3]),
            (([8, 6, 8, 5, 2, 2, 9, 7, 3],), [1, 1, 3, 1, 1, 2, 7, 1, 1]),
            (([3, 8, 7, 1, 2, 9],), [1, 2, 1, 1, 2, 6]),
            (([6, 6, 6, 8, 8, 2, 2, 5, 8, 2],), [1, 2, 3, 4, 5, 1, 2, 3, 9, 1]),
            (([5],), [1]),
            (([8, 5, 7, 6, 1, 8, 6, 3, 2, 8],), [1, 1, 2, 1, 1, 6, 1, 1, 1, 10]),
            (([4],), [1]),
            (([3, 4, 7, 7, 8],), [1, 2, 3, 4, 5]),
            (([3, 8],), [1, 2]),
            (([9, 5, 3, 7, 9, 5, 7],), [1, 1, 1, 3, 5, 1, 2]),
            (([7, 4, 3, 2, 3, 3],), [1, 1, 1, 1, 3, 4]),
            (([4, 1, 8, 3],), [1, 1, 3, 1]),
            (([5, 1, 3, 7, 9],), [1, 1, 2, 4, 5]),
            (([6, 3, 9, 1, 8, 9],), [1, 1, 3, 1, 2, 6]),
            (([7, 7, 7, 2, 8, 7, 1],), [1, 2, 3, 1, 5, 1, 1]),
            (([2, 4, 8, 3],), [1, 2, 3, 1]),
            (([6, 1],), [1, 1]),
            (([1, 3],), [1, 2]),
            (([2, 6, 1, 2, 4, 7, 3, 5, 6],), [1, 2, 1, 2, 3, 6, 1, 2, 3]),
            (([6, 8, 2, 2, 8, 8, 8, 8, 5, 2],), [1, 2, 1, 2, 5, 6, 7, 8, 1, 1]),
            (([2, 6, 5],), [1, 2, 1])]),
        T("max_sliding_window", max_sliding_window, [
            (([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]),
            (([1], 1), [1]),
            (([-5, 3, -8, -7, 8, -6], 3), [3, 3, 8, 8]),
            (([-8, 7, -3, -8, -7, 4, 4, -7, -2, -7], 9), [7, 7]),
            (([-8, 9, -6, -2, 9, -8, 9], 5), [9, 9, 9]),
            (([-8, -2, -8, 8, -5, 0, 4], 2), [-2, -2, 8, 8, 0, 4]),
            (([-6, 9, 0, 8, -4, -6, 9, 9, -3], 6), [9, 9, 9, 9]),
            (([8, -7], 1), [8, -7]),
            (([-3, 6, 8, 4, 1, 5, 9, 5, 2, 0], 4), [8, 8, 8, 9, 9, 9, 9]),
            (([-2, -7, 9], 2), [-2, 9]),
            (([6, 1, 5, 0, -7, -6, 7, 4, -4], 6), [6, 7, 7, 7]),
            (([6, 4, -8], 3), [6]),
            (([8, 9], 2), [9]),
            (([2, 6, 9, 5, -7, -7], 3), [9, 9, 9, 5]),
            (([-7, -8, 0, 9, 5, 0, 3, 2], 1), [-7, -8, 0, 9, 5, 0, 3, 2]),
            (([2, -4, -6, 6, -8, -3, 0, -5], 4), [6, 6, 6, 6, 0]),
            (([3, 6, -7, -4, 5, 3, 8], 3), [6, 6, 5, 5, 8]),
            (([4, 8, -1], 3), [8]),
            (([2, 3, -2, -5, -7, -4, -5], 2), [3, 3, -2, -5, -4, -4]),
            (([-9, 6, 9, -4], 3), [9, 9]),
            (([-9, -5, 4, 8, 2], 5), [8]),
            (([1, -5, 7, -8, 5, 8, 3, 3, 3, 3], 2), [1, 7, 7, 5, 8, 8, 3, 3, 3]),
            (([3, -8, -3, -7, -3, 5, -4, -6], 6), [5, 5, 5]),
            (([-8, -6, -9, 9, -5, 8, -6, 2, -9, -7], 4), [9, 9, 9, 9, 8, 8, 2]),
            (([3, -5, -1, 2, 2, 6, -6, -6, 6, 5], 8), [6, 6, 6]),
            (([0, -7, -5, -6, 1, -1, 6, -4], 1), [0, -7, -5, -6, 1, -1, 6, -4]),
            (([7, 2, -5, 8], 1), [7, 2, -5, 8]),
            (([0, -7, -1, 7, 2, -4, 2, -2, 8], 9), [8]),
            (([1, -2, -3, -2, 3, -2, -3, 7, 6], 6), [3, 3, 7, 7]),
            (([-9], 1), [-9]),
            (([-1, -3, 2, 5, 2, 2, -7, -2], 2), [-1, 2, 5, 5, 2, 2, -2]),
            (([6, -3, 1, -3], 4), [6])]),
        T("first_non_repeating", first_non_repeating, [
            (('aabc',), 'a#bb'),
            (('zz',), 'z#'),
            (('abab',), 'aab#'),
            (('abcaac',), 'aaabbb'),
            (('bc',), 'bb'),
            (('c',), 'c'),
            (('aabb',), 'a#b#'),
            (('aa',), 'a#'),
            (('bacaaccca',), 'bbbbbbbbb'),
            (('cbaaacabba',), 'cccccbb###'),
            (('acbccaacc',), 'aaaaabbbb'),
            (('bacc',), 'bbbb'),
            (('ca',), 'cc'),
            (('abccbbbcbb',), 'aaaaaaaaaa'),
            (('aacaa',), 'a#ccc'),
            (('bcbbcbbcaa',), 'bbcc####a#'),
            (('bababbaca',), 'bba####cc'),
            (('cbbcbcbcb',), 'ccc######'),
            (('ab',), 'aa'),
            (('ccaaccbc',), 'c#a###bb'),
            (('cbbcbcbabb',), 'ccc####aaa'),
            (('cab',), 'ccc'),
            (('a',), 'a'),
            (('acabb',), 'aaccc'),
            (('aabbcbab',), 'a#b#cccc'),
            (('bcbbcbaaa',), 'bbcc##a##'),
            (('aac',), 'a#c'),
            (('abca',), 'aaab'),
            (('baabc',), 'bbb#c'),
            (('ccbacc',), 'c#bbbb'),
            (('cccabccbbb',), 'c##aaaaaaa'),
            (('abcbaaa',), 'aaaaccc'),
            (('baab',), 'bbb#')]),
        T("lru_cache", _lru_ops(LRUCache), [
            ((2, [('put', 1, 1), ('put', 2, 2), ('get', 1), ('put', 3, 3), ('get', 2), ('put', 4, 4), ('get', 1), ('get', 3), ('get', 4)]), [None, None, 1, None, -1, None, -1, 3, 4]),
            ((1, [('put', 1, 1), ('put', 1, 2), ('get', 1)]), [None, None, 2]),
            ((2, [('get', 1), ('get', 1), ('get', 1)]), [-1, -1, -1]),
            ((3, [('get', 4), ('get', 2), ('get', 4), ('get', 1)]), [-1, -1, -1, -1]),
            ((1, [('put', 1, 9), ('put', 1, 3), ('get', 2), ('get', 2), ('put', 3, 8), ('put', 2, 1), ('put', 2, 5), ('get', 1), ('put', 2, 7), ('put', 4, 5), ('put', 4, 5)]), [None, None, -1, -1, None, None, None, -1, None, None, None]),
            ((2, [('put', 2, 1), ('put', 4, 5), ('put', 3, 9), ('put', 1, 8)]), [None, None, None, None]),
            ((2, [('put', 2, 7), ('get', 1), ('put', 3, 5)]), [None, -1, None]),
            ((3, [('put', 4, 1), ('put', 3, 7), ('put', 1, 0), ('put', 3, 9), ('put', 4, 4), ('put', 3, 0)]), [None, None, None, None, None, None]),
            ((2, [('get', 1), ('put', 2, 4), ('get', 2), ('get', 4), ('get', 4), ('get', 3)]), [-1, None, 4, -1, -1, -1]),
            ((1, [('put', 3, 6), ('put', 4, 3), ('get', 2), ('get', 2), ('get', 2), ('get', 1), ('get', 3)]), [None, None, -1, -1, -1, -1, -1]),
            ((3, [('get', 2), ('put', 1, 7), ('put', 4, 6), ('get', 1), ('put', 4, 0), ('get', 2), ('get', 1), ('get', 1), ('get', 2), ('put', 3, 9)]), [-1, None, None, 7, None, -1, 7, 7, -1, None]),
            ((1, [('put', 4, 2), ('put', 3, 9)]), [None, None]),
            ((2, [('get', 4), ('put', 4, 7), ('put', 1, 2), ('get', 3), ('put', 4, 2), ('put', 2, 8), ('get', 1), ('put', 3, 1)]), [-1, None, None, -1, None, None, -1, None]),
            ((3, [('put', 2, 5), ('put', 3, 3), ('put', 2, 3), ('put', 2, 3), ('put', 3, 0)]), [None, None, None, None, None]),
            ((1, [('put', 2, 9), ('put', 4, 5), ('put', 3, 1), ('get', 2), ('put', 3, 3)]), [None, None, None, -1, None]),
            ((2, [('put', 1, 7), ('put', 3, 1), ('put', 1, 6), ('put', 2, 7), ('put', 4, 5), ('get', 4), ('put', 1, 2), ('get', 2), ('get', 4), ('put', 2, 9)]), [None, None, None, None, None, 5, None, -1, 5, None]),
            ((3, [('put', 3, 2), ('put', 2, 0), ('get', 1), ('put', 2, 6), ('put', 2, 3), ('get', 2), ('get', 2), ('put', 3, 4)]), [None, None, -1, None, None, 3, 3, None]),
            ((3, [('put', 1, 5), ('put', 4, 8), ('get', 2), ('put', 1, 7), ('put', 1, 2), ('get', 4), ('put', 1, 8)]), [None, None, -1, None, None, 8, None]),
            ((1, [('put', 4, 1), ('put', 1, 3), ('get', 1), ('put', 4, 8), ('get', 1), ('get', 2)]), [None, None, 3, None, -1, -1]),
            ((3, [('put', 4, 8), ('put', 3, 8), ('put', 2, 7), ('get', 1), ('get', 3)]), [None, None, None, -1, 8]),
            ((1, [('get', 1), ('get', 3), ('put', 2, 5), ('get', 2), ('put', 2, 1), ('get', 4), ('get', 2), ('get', 4), ('put', 4, 5), ('get', 3), ('get', 3)]), [-1, -1, None, 5, None, -1, 1, -1, None, -1, -1]),
            ((1, [('put', 4, 0), ('get', 3), ('put', 1, 1), ('put', 2, 1), ('get', 3), ('get', 2)]), [None, -1, None, None, -1, 1]),
            ((2, [('put', 3, 6), ('get', 4), ('put', 1, 4)]), [None, -1, None]),
            ((1, [('get', 1), ('get', 1), ('put', 3, 1), ('put', 2, 1), ('get', 1), ('put', 3, 8), ('get', 3), ('put', 1, 8), ('put', 1, 2), ('get', 2), ('get', 3), ('put', 2, 4)]), [-1, -1, None, None, -1, None, 8, None, None, -1, -1, None]),
            ((2, [('put', 3, 5), ('put', 3, 0), ('get', 2), ('put', 2, 7), ('get', 4), ('put', 4, 8), ('get', 2), ('put', 3, 3), ('put', 2, 6)]), [None, None, -1, None, -1, None, 7, None, None]),
            ((2, [('put', 1, 1)]), [None]),
            ((3, [('put', 4, 2), ('get', 4), ('put', 3, 9), ('get', 3), ('get', 2), ('get', 4), ('get', 3), ('put', 3, 3), ('get', 3), ('get', 2), ('get', 4), ('get', 3)]), [None, 2, None, 9, -1, 2, 9, None, 3, -1, 2, 3]),
            ((3, [('get', 1), ('get', 1), ('get', 1), ('get', 3), ('get', 2), ('get', 2), ('put', 4, 5), ('put', 4, 2), ('get', 2), ('get', 4), ('put', 2, 8)]), [-1, -1, -1, -1, -1, -1, None, None, -1, 2, None]),
            ((3, [('put', 1, 9), ('put', 2, 1), ('get', 2), ('put', 1, 6), ('put', 1, 0), ('put', 2, 7), ('get', 4), ('put', 1, 8), ('get', 4), ('get', 1)]), [None, None, 1, None, None, None, -1, None, -1, 8]),
            ((2, [('put', 2, 3), ('put', 4, 7), ('put', 1, 7), ('put', 3, 0)]), [None, None, None, None]),
            ((3, [('put', 1, 9), ('get', 3), ('put', 3, 9), ('put', 1, 7), ('get', 3), ('put', 1, 3), ('put', 3, 8), ('get', 4), ('put', 1, 8), ('get', 1), ('put', 1, 4)]), [None, -1, None, None, 9, None, None, -1, None, 8, None]),
            ((2, [('put', 4, 4), ('get', 2)]), [None, -1])]),
    )

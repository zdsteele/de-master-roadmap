"""06 Binary Search  (8 problems)
Theory: halve a sorted (or monotonic-predicate) search space. O(log n).
Two templates: (a) exact match, lo<=hi; (b) "first index where predicate is True",
lo<hi, hi=mid / lo=mid+1. Condition-based search = binary search on the ANSWER
(Koko, perfect square). Beware overflow in other languages: mid = lo + (hi-lo)//2.
"""
from typing import Callable, List
from harness import T, run


def search(nums: List[int], target: int) -> int:
    """Binary Search — LC 704 · Easy
    Task. `nums` is sorted ascending with no repeats. Find where `target` is, using binary search
        (repeatedly check the middle and throw away half), so it runs in O(log n).
    Input. `nums` — a sorted list of unique integers; `target` — the number to find.
    Output. The index (0-based) of `target` in `nums`, or `-1` if it is not there.
    Example. `nums=[-1,0,3,5,9,12], target=9` → `4`. With `target=2` → `-1`.
    Constraints. 1 ≤ n ≤ 10^4.
    Edge cases. length 1; target below the minimum or above the maximum.
    """
    raise NotImplementedError


def search_insert(nums: List[int], target: int) -> int:
    """Search Insert Position — LC 35 · Easy
    Task. `nums` is sorted ascending with no repeats. If `target` is in the list, return its index.
        If not, return the index where it WOULD go to keep the list sorted. Use binary search (O(log
        n)).
    Input. `nums` — a sorted list of unique integers; `target` — an integer.
    Output. An index from `0` to `len(nums)` (`len(nums)` means "at the very end").
    Example. `[1,3,5,6]`: target `5` → `2`; target `2` → `1` (it would go between 1 and 3); target
        `7` → `4`; target `0` → `0`.
    """
    raise NotImplementedError


def first_bad_version(n: int, is_bad_version: Callable[[int], bool]) -> int:
    """First Bad Version — LC 278 · Easy
    Task. Versions 1 to n of a product were released; from some version on, EVERY later version is
        bad too. You are given a function `is_bad_version(v)` that tells whether version `v` is bad,
        but each call is expensive, so use binary search to find the FIRST bad version with as few
        calls as possible (the test fails if you make more than 40 calls).
    Input. `n` — the number of versions; `is_bad_version` — a function you can call with a version
        number, returning `True` or `False`.
    Output. The first bad version number (an `int` from 1 to n).
    Example. `n=5` and versions 4 and 5 are bad → `4`.
    Edge cases. n=1; first version bad; last version the only bad one.
    """
    raise NotImplementedError


def is_perfect_square(num: int) -> bool:
    """Valid Perfect Square — LC 367 · Easy
    Task. Decide whether `num` is a perfect square (1, 4, 9, 16, ...) WITHOUT using `sqrt`, `pow` or
        `**0.5`. Hint: binary search for a number whose square equals `num`.
    Input. `num` — a positive integer.
    Output. `True` if some integer times itself equals `num`, otherwise `False`.
    Example. `16` → `True`; `14` → `False`; `2147483647` → `False`.
    Edge cases. 1 (square of 1); 2.
    """
    raise NotImplementedError


def search_matrix(matrix: List[List[int]], target: int) -> bool:
    """Search a 2D Matrix — LC 74 · Medium
    Task. The matrix has two guarantees: every row is sorted left to right, and the first number of
        each row is bigger than the last number of the row above. So, read row by row, all m·n
        numbers are in one sorted order. Check whether `target` is in it, in O(log(m·n)) (treat it
        as one long sorted list and binary search).
    Input. `matrix` — a list of m rows with n integers each, sorted as described; `target` — an
        integer.
    Output. `True` if `target` appears in the matrix, otherwise `False`.
    Example. `matrix=[[1,3,5,7],[10,11,16,20],[23,30,34,60]]`: target `3` → `True`; target `13` →
        `False`.
    Edge cases. 1×1 matrix; a single row; a target that falls between two rows' ranges.
    """
    raise NotImplementedError


def find_min(nums: List[int]) -> int:
    """Find Minimum in Rotated Sorted Array — LC 153 · Medium
    Task. A sorted list of unique numbers was rotated: some number of items were moved from the
        front to the back (`[0,1,2,4,5,6,7]` rotated becomes `[4,5,6,7,0,1,2]`). Find the smallest
        number in O(log n) (binary search, not a full scan).
    Input. `nums` — a rotated sorted list of unique integers (it may not be rotated at all).
    Output. The minimum value (an `int`).
    Example. `[3,4,5,1,2]` → `1`. `[11,13,15,17]` (not rotated) → `11`.
    """
    raise NotImplementedError


def search_rotated(nums: List[int], target: int) -> int:
    """Search in Rotated Sorted Array — LC 33 · Medium
    Task. Same kind of list as Find Minimum: a sorted list of unique numbers that was rotated at
        some point (e.g. `[4,5,6,7,0,1,2]`). Find where `target` is in O(log n).
    Input. `nums` — a rotated sorted list of unique integers; `target` — an integer.
    Output. The index (0-based) of `target`, or `-1` if it is not in the list.
    Example. `nums=[4,5,6,7,0,1,2]`: target `0` → `4`; target `3` → `-1`.
    Edge cases. length 1–2 (`[3,1]` target 1); not rotated.
    """
    raise NotImplementedError


def min_eating_speed(piles: List[int], h: int) -> int:
    """Koko Eating Bananas — LC 875 · Medium
    Task. Koko has several piles of bananas and `h` hours. Each hour she picks ONE pile and eats up
        to `k` bananas from it (if the pile has fewer than `k`, she finishes it and wastes the rest
        of that hour). Find the smallest whole number `k` that lets her finish all the piles within
        `h` hours. (Binary search on the answer `k`.)
    Input. `piles` — a list of positive integers (bananas per pile); `h` — the number of hours
        available (at least the number of piles).
    Output. The minimum eating speed `k` (an `int`).
    Example. `piles=[3,6,7,11], h=8` → `4`. `[30,11,23,4,20], h=5` → `30`.
    Constraints. 1 ≤ n ≤ 10^4; n ≤ h ≤ 10^9; 1 ≤ pile ≤ 10^9.
    Target. O(n log max). Pattern: "minimum capacity/rate such that feasible" = binary search on the
        answer.
    """
    raise NotImplementedError


def _fbv(n, bad):
    calls = [0]
    def is_bad(v):
        calls[0] += 1
        return v >= bad
    res = first_bad_version(n, is_bad)
    return res if calls[0] <= 40 else f"{res} but {calls[0]} API calls (too many)"


if __name__ == "__main__":
    run(
        T("binary_search", search, [(([-1,0,3,5,9,12],9),4),(([-1,0,3,5,9,12],2),-1),(([5],5),0),(([5],-5),-1),(([1,2],2),1),(([1,2],1),0)]),
        T("search_insert_position", search_insert, [(([1,3,5,6],5),2),(([1,3,5,6],2),1),(([1,3,5,6],7),4),(([1,3,5,6],0),0),(([1],1),0)]),
        T("first_bad_version", _fbv, [((5,4),4),((1,1),1),((10,1),1),((10,10),10),((2126753390,1702766719),1702766719)]),
        T("valid_perfect_square", is_perfect_square, [((16,),True),((14,),False),((1,),True),((2147483647,),False),((808201,),True),((2,),False)]),
        T("search_2d_matrix", search_matrix, [(([[1,3,5,7],[10,11,16,20],[23,30,34,60]],3),True),(([[1,3,5,7],[10,11,16,20],[23,30,34,60]],13),False),(([[1]],1),True),(([[1]],2),False),(([[1,3]],3),True)]),
        T("find_min_rotated", find_min, [(([3,4,5,1,2],),1),(([4,5,6,7,0,1,2],),0),(([11,13,15,17],),11),(([1],),1),(([2,1],),1)]),
        T("search_rotated", search_rotated, [(([4,5,6,7,0,1,2],0),4),(([4,5,6,7,0,1,2],3),-1),(([1],0),-1),(([1],1),0),(([3,1],1),1),(([5,1,3],3),2)]),
        T("koko_bananas", min_eating_speed, [(([3,6,7,11],8),4),(([30,11,23,4,20],5),30),(([30,11,23,4,20],6),23),(([1],1),1),(([312884470],312884469),2)]),
    )

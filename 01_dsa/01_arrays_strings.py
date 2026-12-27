"""01 Arrays & Strings  (19 problems)  - run: python 01_arrays_strings.py [filter]
Theory: big-O, static vs dynamic arrays (amortised O(1) append), string immutability
(build with list + join, never += in a loop), in-place two-index rewrite patterns.
"""
from typing import List

from harness import T, fuzz, run


def find_closest_number(nums: List[int]) -> int:
    """Find Closest Number to Zero — LC 2239 · Easy
    Task. Find the number in the list that is closest to zero. If a negative and a positive number
        are equally close (like -1 and 1), the positive one wins.
    Input. `nums` — a list of integers.
    Output. One integer from `nums`: the one with the smallest absolute value (the tie goes to the
        larger number).
    Example. `nums=[-4,-2,1,4,8]` → `1`, because the distances from 0 are 4,2,1,4,8 and the smallest
        is 1.
    Example. `nums=[2,-1,1]` → `1`: `-1` and `1` are equally close, so return the larger one.
    Constraints. 1 ≤ n ≤ 1000; -10^5 ≤ nums[i] ≤ 10^5.
    Target. O(n) time, O(1) space.
    Edge cases. single element; only negatives; `0` present; `[5,-5]` (tie → 5).
    """
    raise NotImplementedError
    


def merge_alternately(word1: str, word2: str) -> str:
    """Merge Strings Alternately — LC 1768 · Easy
    Task. Weave two words together one letter at a time: first letter of `word1`, first letter of
        `word2`, second of `word1`, second of `word2`, and so on. When one word runs out, add the
        rest of the other word at the end.
    Input. `word1`, `word2` — two strings.
    Output. One new string with the letters interleaved.
    Example. `word1="abc", word2="pqr"` → `"apbqcr"`.
    Example. `"ab", "pqrs"` → `"apbqrs"` (word1 ends after `b`, so the leftover `rs` is added at the
        end).
    Constraints. 1 ≤ len ≤ 100, lowercase letters.
    Target. O(n+m) time/space.
    Edge cases. one empty string; unequal lengths either way.
    """
    raise NotImplementedError



def roman_to_int(s: str) -> int:
    """Roman to Integer — LC 13 · Easy
    Task. Convert a Roman numeral to a normal number. Symbols: I=1 V=5 X=10 L=50 C=100 D=500 M=1000.
        Normally you add the values, but a smaller symbol written before a larger one is subtracted
        (`IV`=4, `IX`=9, `XL`=40, `XC`=90, `CD`=400, `CM`=900).
    Input. `s` — a valid Roman numeral string.
    Output. The integer value, as an `int`.
    Example. `"MCMXCIV"` → `1994` (1000 + 900 + 90 + 4).
    Example. `"LVIII"` → `58` (50 + 5 + 1 + 1 + 1).
    Constraints. 1 ≤ len ≤ 15; valid numeral in [1, 3999].
    Target. O(n) time, O(1) space.
    Edge cases. last character (no `i+1`); `"IV"`; `"MMMCMXCIX"`=3999.
    """
    raise NotImplementedError



def is_subsequence(s: str, t: str) -> bool:
    """Is Subsequence — LC 392 · Easy
    Task. Check whether `s` can be made from `t` by deleting some letters of `t` (possibly none)
        WITHOUT changing the order of the rest. The letters of `s` must appear in `t` in the same
        order, but not necessarily next to each other.
    Input. `s`, `t` — two strings.
    Output. `True` if `s` is a subsequence of `t`, otherwise `False`.
    Example. `s="abc", t="ahbgdc"` → `True` (a, then b, then c appear in that order). `s="axc"` →
        `False` (there is no `x` in `t`).
    Constraints. 0 ≤ len(s) ≤ 100; 0 ≤ len(t) ≤ 10^4.
    Target. O(len t) time, O(1) space.
    Edge cases. `s=""` is always True; `t=""` with non-empty `s` is False; repeated letters (`"aaa"`
        in `"aa"`).
    """
    raise NotImplementedError


def max_profit(prices: List[int]) -> int:
    """Best Time to Buy and Sell Stock — LC 121 · Easy
    Task. `prices[i]` is a stock's price on day i. You may buy on one day and sell on a LATER day
        (once, or not at all). Find the biggest profit you could make.
    Input. `prices` — a list of integers, one price per day.
    Output. The maximum profit as an `int`; `0` if no profit is possible.
    Example. `[7,1,5,3,6,4]` → `5` (buy at 1, sell at 6). `[7,6,4,3,1]` → `0` (prices only fall, so
        do not trade).
    Constraints. 1 ≤ n ≤ 10^5; 0 ≤ prices[i] ≤ 10^4.
    Target. O(n), O(1).
    Edge cases. length 1; strictly decreasing; all equal.
    """
    raise NotImplementedError


    


def longest_common_prefix(strs: List[str]) -> str:
    """Longest Common Prefix — LC 14 · Easy
    Task. Find the longest piece from the START of the words that every word begins with.
    Input. `strs` — a list of lowercase strings.
    Output. The longest common prefix as a string; `""` (empty string) if the words share no first
        letter.
    Example. `["flower","flow","flight"]` → `"fl"`. `["dog","racecar","car"]` → `""`.
    Constraints. 1 ≤ n ≤ 200; 0 ≤ len ≤ 200; lowercase.
    Target. O(total characters).
    Edge cases. one string; empty string in the list; one string is a prefix of another.
    """
    raise NotImplementedError


def summary_ranges(nums: List[int]) -> List[str]:
    """Summary Ranges — LC 228 · Easy
    Task. The list is sorted with no duplicates. Group the numbers into runs of consecutive values
        (each step +1) and describe each run as text: `"a->b"` for a run of 2 or more numbers, or
        just `"a"` when the run is a single number.
    Input. `nums` — a sorted list of unique integers (may be empty).
    Output. A list of strings, one per run, in order. An empty input gives `[]`.
    Example. `[0,1,2,4,5,7]` → `["0->2","4->5","7"]`. `[0,2,3,4,6,8,9]` → `["0","2->4","6","8->9"]`.
    Constraints. 0 ≤ n ≤ 20; values fit in int32 (so `b - a` can overflow in other languages — not
        in Python).
    Target. O(n).
    Edge cases. empty input; negatives; one long run; no runs at all.
    """
    raise NotImplementedError
    


def remove_duplicates(nums: List[int]) -> int:
    """Remove Duplicates from Sorted Array — LC 26 · Easy
    Task. `nums` is sorted. Remove the duplicates IN PLACE (edit the same list, do not build a new
        one) so that each value appears once, keeping the order. Put the unique values at the front
        of `nums`; whatever is left after them does not matter.
    Input. `nums` — a sorted list of integers (it is changed by your function).
    Output. `k`, the number of unique values (an `int`). The test then reads the first `k` slots of
        `nums` and expects the unique values in order.
    Example. `[0,0,1,1,1,2,2,3,3,4]` → return `5`, and `nums[:5]` must be `[0,1,2,3,4]`.
    Constraints. 1 ≤ n ≤ 3·10^4; sorted non-decreasing.
    Target. O(n), O(1).
    Edge cases. all equal; already unique; length 1.
    """
    raise NotImplementedError


def remove_element(nums: List[int], val: int) -> int:
    """Remove Element — LC 27 · Easy
    Task. Remove every occurrence of the number `val` from `nums` IN PLACE (edit the same list).
        Move the values that are not `val` to the front; what is left after them does not matter.
    Input. `nums` — a list of integers (it is changed by your function); `val` — the number to
        remove.
    Output. `k`, how many values are NOT `val` (an `int`). The test reads the first `k` slots of
        `nums`; their order does not matter.
    Example. `nums=[0,1,2,2,3,0,4,2], val=2` → return `5`, and `nums[:5]` holds `0,1,3,0,4` in any
        order.
    Constraints. 0 ≤ n ≤ 100; 0 ≤ nums[i], val ≤ 50 (LC).
    Target. O(n), O(1).
    Edge cases. empty; no occurrences; all occurrences.
    """
    raise NotImplementedError


def merge_sorted_array(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    """Merge Sorted Array — LC 88 · Easy
    Task. `nums1` and `nums2` are both sorted. `nums1` has extra empty room at the end: its first
        `m` slots are the real values, and the last `n` slots are placeholder zeros to be
        overwritten. Merge all of `nums2` into `nums1` IN PLACE so that `nums1` ends up fully
        sorted.
    Input. `nums1` — length `m+n`, first `m` values sorted, then `n` zeros (changed by your
        function); `m` — number of real values in `nums1`; `nums2` — `n` sorted values; `n` — its
        length.
    Output. Nothing to return: change `nums1` itself. The test looks at `nums1` afterwards.
    Example. `nums1=[1,2,3,0,0,0], m=3, nums2=[2,5,6], n=3` → `nums1` becomes `[1,2,2,3,5,6]`.
    Constraints. 0 ≤ m,n ≤ 200; 1 ≤ m+n ≤ 200.
    Target. O(m+n), O(1).
    Edge cases. `n=0`; `m=0`; all of nums2 smaller than nums1 (loop on nums2 remainder).
    """
    raise NotImplementedError

def max_profit_ii(prices: List[int]) -> int:
    """Best Time to Buy and Sell Stock II — LC 122 · Medium
    Task. Same idea as Best Time to Buy and Sell Stock, but now you may buy and sell as many times
        as you like. You can hold only one share at a time (sell before you buy again; selling and
        buying on the same day is allowed). Find the biggest total profit.
    Input. `prices` — a list of integers, one price per day.
    Output. The maximum total profit as an `int` (`0` if prices only fall).
    Example. `[7,1,5,3,6,4]` → `7` (buy at 1 sell at 5 = +4, then buy at 3 sell at 6 = +3).
        `[1,2,3,4,5]` → `4`.
    Constraints. 1 ≤ n ≤ 3·10^4.
    Target. O(n), O(1).
    Edge cases. decreasing → 0; single day; alternating `[1,5,1,5]` → 8.
    """
    raise NotImplementedError

    


def remove_duplicates_ii(nums: List[int]) -> int:
    """Remove Duplicates from Sorted Array II — LC 80 · Medium
    Task. Like Remove Duplicates, but each value may stay up to TWICE. `nums` is sorted; edit it IN
        PLACE so every value appears at most two times, keeping the order, with the kept values at
        the front.
    Input. `nums` — a sorted list of integers (changed by your function).
    Output. `k`, the length of the result (an `int`). The test reads the first `k` slots of `nums`.
    Example. `[1,1,1,2,2,3]` → return `5`, and `nums[:5]` must be `[1,1,2,2,3]`.
    Constraints. 1 ≤ n ≤ 3·10^4; sorted.
    Target. O(n), O(1).
    Edge cases. `[1,1,1]`; length 1–2; a value repeated 4+ times.
    """
    raise NotImplementedError





def sort_colors(nums: List[int]) -> None:
    """Sort Colors — LC 75 · Medium
    Task. `nums` contains only the numbers 0, 1 and 2. Sort it IN PLACE into the order 0s, then 1s,
        then 2s, without calling `sort()`. Try to do it in a single pass.
    Input. `nums` — a list containing only 0, 1, 2 (changed by your function).
    Output. Nothing to return: sort `nums` itself. The test looks at `nums` afterwards.
    Example. `[2,0,2,1,1,0]` → `nums` becomes `[0,0,1,1,2,2]`.
    Constraints. 1 ≤ n ≤ 300.
    Target. O(n), O(1). (Two-pass counting sort is the fallback answer.)
    Edge cases. all same; already sorted; reverse sorted.
    """
    raise NotImplementedError

    

def product_except_self(nums: List[int]) -> List[int]:
    """Product of Array Except Self — LC 238 · Medium
    Task. Build a new list where each position holds the product of ALL the other numbers
        (everything except the number at that position). Do not use division.
    Input. `nums` — a list of integers (length at least 2; may contain zeros and negatives).
    Output. A new list `answer` of the same length, where `answer[i]` = product of every `nums[j]`
        with `j != i`.
    Example. `[1,2,3,4]` → `[24,12,8,6]` (for the first slot: 2·3·4 = 24). `[-1,1,0,-3,3]` →
        `[0,0,9,0,0]`.
    Constraints. 2 ≤ n ≤ 10^5; products fit in 32-bit.
    Target. O(n) time, O(1) extra.
    Edge cases. one zero (only that slot non-zero); two zeros (all zero); negatives.
    """
    raise NotImplementedError

def h_index(citations: List[int]) -> int:
    """H-Index — LC 274 · Medium
    Task. Each number in `citations` is how many times one of a researcher's papers was cited. The
        h-index is the largest number `h` such that at least `h` papers have at least `h` citations
        each.
    Input. `citations` — a list of non-negative integers.
    Output. The h-index as an `int`.
    Example. `[3,0,6,1,5]` → `3` (three papers — 3, 6 and 5 — have at least 3 citations). `[1,3,1]`
        → `1`.
    Constraints. 1 ≤ n ≤ 5000; 0 ≤ c ≤ 1000.
    Target. O(n log n) or O(n).
    Edge cases. all zeros → 0; one paper with huge count → 1; all equal.
    """
    raise NotImplementedError


def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """Merge Intervals — LC 56 · Medium
    Task. Each interval is `[start, end]`. Combine every group of intervals that overlap into one
        interval that covers them all. Intervals that only touch (like `[1,4]` and `[4,5]`) also
        count as overlapping.
    Input. `intervals` — a list of `[start, end]` pairs, in any order.
    Output. A list of non-overlapping `[start, end]` intervals, sorted by start.
    Example. `[[1,3],[2,6],[8,10],[15,18]]` → `[[1,6],[8,10],[15,18]]` (the first two overlap and
        merge).
    Constraints. 1 ≤ n ≤ 10^4; 0 ≤ start ≤ end ≤ 10^4.
    Target. O(n log n).
    Edge cases. unsorted input; one interval fully inside another; single-point intervals `[0,0]`.
        This is the DE "sessions/overlaps" primitive.
    """
    raise NotImplementedError


def spiral_order(matrix: List[List[int]]) -> List[int]:
    """Spiral Matrix — LC 54 · Medium
    Task. Read the matrix in a clockwise spiral: along the top row left to right, down the right
        column, back along the bottom row right to left, up the left column, then spiral inward.
    Input. `matrix` — a list of rows (m rows × n columns of integers).
    Output. A flat list of all m·n values in spiral order.
    Example. `[[1,2,3],[4,5,6],[7,8,9]]` → `[1,2,3,6,9,8,7,4,5]`.
    Constraints. 1 ≤ m,n ≤ 10.
    Target. O(m·n), O(1) extra.
    Edge cases. one row; one column; 1×1.
    """
    raise NotImplementedError

def zigzag_convert(s: str, num_rows: int) -> str:
    """Zigzag Conversion — LC 6 · Medium
    Task. Write the letters of `s` in a zigzag down and up `num_rows` rows (down the rows, then
        diagonally back up, repeat), then read the rows one after another from the top row to the
        bottom row.
    Input. `s` — a string; `num_rows` — how many rows to use.
    Output. The string you get by joining row 1, then row 2, and so on.
    Example. `"PAYPALISHIRING"` with 3 rows is laid out as the rows `P···A···H···N` /
        `A·P·L·S·I·I·G` / `Y···I···R` (dots are empty spaces), so the answer is `"PAHN" + "APLSIIG"
        + "YIR"` = `"PAHNAPLSIIGYIR"`.
    Example. With 1 row nothing moves: `"AB"`, 1 row → `"AB"`.
    Constraints. 1 ≤ len ≤ 1000; 1 ≤ numRows ≤ 1000.
    Target. O(n).
    Edge cases. `num_rows=1`; `num_rows >= len(s)`.
    """
    raise NotImplementedError

def rotate_image(matrix: List[List[int]]) -> None:
    """Rotate Image — LC 48 · Medium
    Task. Rotate a square grid 90° clockwise, IN PLACE (edit the same grid; do not build a second
        one). The first row becomes the last column, the second row the second-to-last column, and
        so on.
    Input. `matrix` — an n×n list of lists of integers (changed by your function).
    Output. Nothing to return: rotate `matrix` itself. The test looks at it afterwards.
    Example. `[[1,2,3],[4,5,6],[7,8,9]]` → `matrix` becomes `[[7,4,1],[8,5,2],[9,6,3]]`.
    Constraints. 1 ≤ n ≤ 20.
    Target. O(n²), O(1).
    Edge cases. 1×1; 2×2; odd vs even n.
    """
    raise NotImplementedError


# ---- wrappers for in-place problems (they call YOUR function) ----
def _rd(nums):
    k = remove_duplicates(nums); return nums[:k]
def _re(nums, v):
    k = remove_element(nums, v); return sorted(nums[:k])
def _ms(a, m, b, n):
    merge_sorted_array(a, m, b, n); return a
def _rd2(nums):
    k = remove_duplicates_ii(nums); return nums[:k]
def _sc(nums):
    sort_colors(nums); return nums
def _ri(mx):
    rotate_image(mx); return mx


# ---- reference solutions + generators for fuzz() (many extra cases, so a solution that only handles the hand-written ones can't pass) ----
def _merge_slow(intervals):
    """Obviously-correct, deliberately different from the sort-and-sweep answer: keep merging any two overlapping intervals until none overlap."""
    groups, changed = [list(i) for i in intervals], True
    while changed:
        changed = False
        for a in range(len(groups)):
            for b in range(a + 1, len(groups)):
                if groups[a][0] <= groups[b][1] and groups[b][0] <= groups[a][1]:
                    groups[a] = [min(groups[a][0], groups[b][0]), max(groups[a][1], groups[b][1])]
                    del groups[b]
                    changed = True
                    break
            if changed:
                break
    return sorted(groups)
def _intervals_gen(rng):
    return ([[s, s + rng.randint(0, 3)] for s in (rng.randint(0, 12) for _ in range(rng.randint(1, 10)))],)

def _ints(rng, lo, hi, n_lo, n_hi):
    return [rng.randint(lo, hi) for _ in range(rng.randint(n_lo, n_hi))]
def _sorted_ints(rng, lo, hi, n_lo, n_hi):
    return sorted(_ints(rng, lo, hi, n_lo, n_hi))
def _word(rng, alphabet, n_lo, n_hi):
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(n_lo, n_hi)))


# find_closest_number: smallest |x|, a tie goes to the larger value
def _fcn_ref(nums):
    return min(nums, key=lambda x: (abs(x), -x))
def _fcn_gen(rng):
    return (_ints(rng, -6, 6, 1, 8),)

# merge_alternately
def _ma_ref(a, b):
    out = ""
    for i in range(max(len(a), len(b))):
        out += a[i:i + 1] + b[i:i + 1]
    return out
def _ma_gen(rng):
    return (_word(rng, "abcdef", 0, 6), _word(rng, "pqrstu", 0, 6))

# roman_to_int: generate a numeral from 1..3999, then decode it a different way (spell subtractive pairs out as additions)
def _to_roman(n):
    out = ""
    for v, s in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out, n = out + s, n - v
    return out
def _roman_ref(s):
    for sub, add in (("CM", "DCCCC"), ("CD", "CCCC"), ("XC", "LXXXX"), ("XL", "XXXX"), ("IX", "VIIII"), ("IV", "IIII")):
        s = s.replace(sub, add)
    return sum({"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}[c] for c in s)
def _roman_gen(rng):
    return (_to_roman(rng.randint(1, 3999)),)

# is_subsequence: longest common subsequence length == len(s)
def _isub_ref(s, t):
    dp = [[0] * (len(t) + 1) for _ in range(len(s) + 1)]
    for i in range(len(s)):
        for j in range(len(t)):
            dp[i + 1][j + 1] = dp[i][j] + 1 if s[i] == t[j] else max(dp[i][j + 1], dp[i + 1][j])
    return dp[-1][-1] == len(s)
def _isub_gen(rng):
    return (_word(rng, "abc", 0, 4), _word(rng, "abc", 0, 9))

# max_profit (one transaction): try every buy/sell pair
def _mp_ref(prices):
    return max([0] + [prices[j] - prices[i] for i in range(len(prices)) for j in range(i + 1, len(prices))])
def _mp_gen(rng):
    return (_ints(rng, 0, 10, 1, 9),)

# longest_common_prefix: longest k such that every word starts with the first word's first k letters
def _lcp_ref(strs):
    return next(strs[0][:k] for k in range(len(strs[0]), -1, -1) if all(w.startswith(strs[0][:k]) for w in strs))
def _lcp_gen(rng):
    return ([_word(rng, "ab", 0, 5) for _ in range(rng.randint(1, 5))],)

# summary_ranges: split a sorted unique list wherever the gap is not exactly 1
def _sr_ref(nums):
    groups = []
    for x in nums:
        if groups and x == groups[-1][-1] + 1:
            groups[-1].append(x)
        else:
            groups.append([x])
    return [str(g[0]) if len(g) == 1 else f"{g[0]}->{g[-1]}" for g in groups]
def _sr_gen(rng):
    return (sorted(rng.sample(range(-3, 14), rng.randint(0, 8))),)

# remove_duplicates (wrapper returns nums[:k])
def _rd_ref(nums):
    return sorted(set(nums))
def _rd_gen(rng):
    return (_sorted_ints(rng, 0, 6, 0, 10),)

# remove_element (wrapper returns sorted(nums[:k]))
def _re_ref(nums, val):
    return sorted(x for x in nums if x != val)
def _re_gen(rng):
    return (_ints(rng, 0, 4, 0, 8), rng.randint(0, 4))

# merge_sorted_array (wrapper returns the merged nums1)
def _ms_ref(a, m, b, n):
    return sorted(a[:m] + b[:n])
def _ms_gen(rng):
    m, n = rng.randint(0, 5), rng.randint(0, 5)
    if m + n == 0:
        n = 1
    return (_sorted_ints(rng, -3, 6, m, m) + [0] * n, m, _sorted_ints(rng, -3, 6, n, n), n)

# max_profit_ii (any number of transactions): a small state machine, different from "add every rise"
def _mp2_ref(prices):
    cash, hold = 0, float("-inf")
    for p in prices:
        cash, hold = max(cash, hold + p), max(hold, cash - p)
    return cash
def _mp2_gen(rng):
    return (_ints(rng, 0, 10, 1, 9),)

# remove_duplicates_ii (wrapper returns nums[:k]): keep at most two of each value
def _rd2_ref(nums):
    return [x for i, x in enumerate(nums) if nums[:i].count(x) < 2]
def _rd2_gen(rng):
    return (_sorted_ints(rng, 0, 5, 1, 12),)

# sort_colors (wrapper returns the list)
def _sc_ref(nums):
    return sorted(nums)
def _sc_gen(rng):
    return (_ints(rng, 0, 2, 1, 10),)

# product_except_self: multiply every other element, the slow way (zeros and negatives included)
def _pes_ref(nums):
    out = []
    for i in range(len(nums)):
        p = 1
        for j, x in enumerate(nums):
            if j != i:
                p *= x
        out.append(p)
    return out
def _pes_gen(rng):
    return (_ints(rng, -3, 3, 2, 6),)

# h_index: the largest h for which at least h papers have >= h citations
def _hi_ref(citations):
    return max(h for h in range(len(citations) + 1) if sum(c >= h for c in citations) >= h)
def _hi_gen(rng):
    return (_ints(rng, 0, 10, 1, 8),)

# spiral_order: peel off the top row, rotate what is left counter-clockwise, repeat
def _spiral_ref(matrix):
    out, rest = [], [row[:] for row in matrix]
    while rest:
        out += rest.pop(0)
        rest = [list(col) for col in zip(*rest)][::-1]
    return out
def _grid_gen(rng):
    rows, cols = rng.randint(1, 8), rng.randint(1, 8)
    return ([[r * cols + c + 1 for c in range(cols)] for r in range(rows)],)

# zigzag_convert: walk down and up the rows, dropping each letter in its row
def _zz_ref(s, num_rows):
    rows, r, step = [""] * num_rows, 0, 1
    for ch in s:
        rows[r] += ch
        if num_rows > 1:
            step = 1 if r == 0 else -1 if r == num_rows - 1 else step
            r += step
    return "".join(rows)
def _zz_gen(rng):
    return (_word(rng, "ABCDEFGH", 1, 14), rng.randint(1, 5))

# rotate_image (wrapper returns the matrix): clockwise = reverse the rows, then transpose
def _rot_ref(matrix):
    return [list(col) for col in zip(*matrix[::-1])]
def _square_gen(rng):
    n = rng.randint(1, 6)
    return ([[rng.randint(0, 9) for _ in range(n)] for _ in range(n)],)


if __name__ == "__main__":
    run(
        T("find_closest_number", find_closest_number, [(([-4,-2,1,4,8],),1),(([2,-1,1],),1),(([-3],),-3),(([5,-5],),5),(([0,3],),0),(([-100000,100000],),100000)] + fuzz(_fcn_ref, _fcn_gen)),
        T("merge_alternately", merge_alternately, [(("abc","pqr"),"apbqcr"),(("ab","pqrs"),"apbqrs"),(("abcd","pq"),"apbqcd"),(("","x"),"x"),(("x",""),"x")] + fuzz(_ma_ref, _ma_gen)),
        T("roman_to_int", roman_to_int, [(("III",),3),(("LVIII",),58),(("MCMXCIV",),1994),(("IV",),4),(("IX",),9),(("XLII",),42),(("MMMCMXCIX",),3999)] + fuzz(_roman_ref, _roman_gen)),
        T("is_subsequence", is_subsequence, [(("abc","ahbgdc"),True),(("axc","ahbgdc"),False),(("",""),True),(("a",""),False),(("","abc"),True),(("aaa","aa"),False),
                                                (("b","abc"),True),(("ab","abc"),True),(("abc","abcxyz"),True),(("a","aaa"),True),(("c","abc"),True)] + fuzz(_isub_ref, _isub_gen)),
        T("max_profit", max_profit, [(([7,1,5,3,6,4],),5),(([7,6,4,3,1],),0),(([1],),0),(([1,2],),1),(([2,4,1],),2),(([3,3,3],),0)] + fuzz(_mp_ref, _mp_gen)),
        T("longest_common_prefix", longest_common_prefix, [((["flower","flow","flight"],),"fl"),((["dog","racecar","car"],),""),((["a"],),"a"),((["",""],),""),((["ab","ab"],),"ab"),((["abc","ab","abcd"],),"ab")] + fuzz(_lcp_ref, _lcp_gen)),
        T("summary_ranges", summary_ranges, [(([0,1,2,4,5,7],),["0->2","4->5","7"]),(([0,2,3,4,6,8,9],),["0","2->4","6","8->9"]),(([],),[]),(([-1],),["-1"]),(([1,2],),["1->2"])] + fuzz(_sr_ref, _sr_gen)),
        T("remove_duplicates", _rd, [(([1,1,2],),[1,2]),(([0,0,1,1,1,2,2,3,3,4],),[0,1,2,3,4]),(([1],),[1]),(([],),[]),(([2,2,2],),[2])] + fuzz(_rd_ref, _rd_gen)),
        T("remove_element", _re, [(([3,2,2,3],3),[2,2]),(([0,1,2,2,3,0,4,2],2),[0,0,1,3,4]),(([],1),[]),(([1],1),[]),(([1,2],3),[1,2])] + fuzz(_re_ref, _re_gen)),
        T("merge_sorted_array", _ms, [(([1,2,3,0,0,0],3,[2,5,6],3),[1,2,2,3,5,6]),(([1],1,[],0),[1]),(([0],0,[1],1),[1]),(([4,5,6,0,0,0],3,[1,2,3],3),[1,2,3,4,5,6])] + fuzz(_ms_ref, _ms_gen)),
        T("max_profit_ii", max_profit_ii, [(([7,1,5,3,6,4],),7),(([1,2,3,4,5],),4),(([7,6,4,3,1],),0),(([1],),0),(([1,5,1,5],),8)] + fuzz(_mp2_ref, _mp2_gen)),
        T("remove_duplicates_ii", _rd2, [(([1,1,1,2,2,3],),[1,1,2,2,3]),(([0,0,1,1,1,1,2,3,3],),[0,0,1,1,2,3,3]),(([1],),[1]),(([1,1,1],),[1,1])] + fuzz(_rd2_ref, _rd2_gen)),
        T("sort_colors", _sc, [(([2,0,2,1,1,0],),[0,0,1,1,2,2]),(([2,0,1],),[0,1,2]),(([0],),[0]),(([1,1,0],),[0,1,1]),(([2,2,2],),[2,2,2])] + fuzz(_sc_ref, _sc_gen)),
        T("product_except_self", product_except_self, [(([1,2,3,4],),[24,12,8,6]),(([-1,1,0,-3,3],),[0,0,9,0,0]),(([2,3],),[3,2]),(([0,0],),[0,0])] + fuzz(_pes_ref, _pes_gen)),
        T("h_index", h_index, [(([3,0,6,1,5],),3),(([1,3,1],),1),(([0],),0),(([100],),1),(([4,4,4,4],),4)] + fuzz(_hi_ref, _hi_gen)),
        T("merge_intervals", merge_intervals, [(([[1,3],[2,6],[8,10],[15,18]],),[[1,6],[8,10],[15,18]]),(([[1,4],[4,5]],),[[1,5]]),(([[1,4],[0,4]],),[[0,4]]),(([[1,4],[2,3]],),[[1,4]]),(([[1,4],[0,0]],),[[0,0],[1,4]]),
            # from LeetCode submissions that the small cases above missed:
            (([[2,3],[4,5],[6,7],[8,9],[1,10]],),[[1,10]]),(([[0,0],[1,2],[5,5],[2,4],[3,3],[5,6],[5,6],[4,6],[0,0],[1,2],[0,2],[4,5]],),[[0,6]])]
            + fuzz(_merge_slow, _intervals_gen)),
        T("spiral_order", spiral_order, [(([[1,2,3],[4,5,6],[7,8,9]],),[1,2,3,6,9,8,7,4,5]),(([[1,2,3,4],[5,6,7,8],[9,10,11,12]],),[1,2,3,4,8,12,11,10,9,5,6,7]),(([[1]],),[1]),(([[1,2]],),[1,2]),(([[1],[2]],),[1,2])] + fuzz(_spiral_ref, _grid_gen)),
        T("zigzag_convert", zigzag_convert, [(("PAYPALISHIRING",3),"PAHNAPLSIIGYIR"),(("PAYPALISHIRING",4),"PINALSIGYAHRPI"),(("A",1),"A"),(("AB",1),"AB")] + fuzz(_zz_ref, _zz_gen)),
        T("rotate_image", _ri, [(([[1,2,3],[4,5,6],[7,8,9]],),[[7,4,1],[8,5,2],[9,6,3]]),(([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]],),[[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]),(([[1]],),[[1]]),(([[1,2],[3,4]],),[[3,1],[4,2]])] + fuzz(_rot_ref, _square_gen)),
    )

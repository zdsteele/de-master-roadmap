"""12 Dynamic Programming  (10 problems)
Theory: overlapping subproblems + optimal substructure. Recipe: (1) define state in words
("best answer using first i items"), (2) recurrence, (3) base cases, (4) order of evaluation,
(5) compress space. Top-down = recursion + @functools.cache; bottom-up = table.
For each problem write BOTH versions once. 1-D (stairs, rob), 2-D grid (paths), sequence
(LIS, LCS), unbounded knapsack (coin change).
"""
from typing import List
from functools import cache  # noqa: F401
from harness import T, run


def fib(n: int) -> int:
    """Fibonacci Number — LC 509 · Easy
    Task. Fibonacci numbers: F(0) = 0, F(1) = 1, and every later number is the sum of the two before
        it: F(n) = F(n−1) + F(n−2). So the sequence is 0, 1, 1, 2, 3, 5, 8, ...
    Input. `n` — an integer from 0 to 30.
    Output. F(n) as an `int`.
    Example. `fib(4)` → `3` (the sequence 0, 1, 1, 2, 3).
    """
    raise NotImplementedError


def climb_stairs(n: int) -> int:
    """Climbing Stairs — LC 70 · Easy
    Task. You are climbing a staircase with `n` steps. Each move is either 1 step or 2 steps. Count
        how many different sequences of moves get you exactly to the top.
    Input. `n` — the number of steps (1 or more).
    Output. The number of distinct ways (an `int`).
    Example. `n=3` → `3` (1+1+1, 1+2, 2+1).
    """
    raise NotImplementedError


def min_cost_climbing_stairs(cost: List[int]) -> int:
    """Min Cost Climbing Stairs — LC 746 · Easy
    Task. `cost[i]` is the price you pay when you STEP OFF stair i, and then you can climb either 1
        or 2 stairs. You may start on stair 0 or stair 1. The "top" is one position past the last
        stair. Find the cheapest way to reach the top.
    Input. `cost` — a list of non-negative integers.
    Output. The minimum total cost (an `int`).
    Example. `[10,15,20]` → `15` (start on stair 1, pay 15, jump 2 to the top).
        `[1,100,1,1,1,100,1,1,100,1]` → `6`.
    """
    raise NotImplementedError


def rob(nums: List[int]) -> int:
    """House Robber — LC 198 · Medium
    Task. Houses stand in a row; `nums[i]` is the money in house i. You cannot rob two houses that
        are next to each other. Find the most money you can take.
    Input. `nums` — a list of non-negative integers.
    Output. The maximum amount you can rob (an `int`).
    Example. `[2,7,9,3,1]` → `12` (rob 2 + 9 + 1).
    Edge cases. one house; `[2,1,1,2]` → 4 (greedy picking the largest fails).
    """
    raise NotImplementedError


def unique_paths(m: int, n: int) -> int:
    """Unique Paths — LC 62 · Medium
    Task. A robot stands at the top-left corner of an m × n grid and wants to reach the bottom-right
        corner. It can only move right or down. Count the different paths.
    Input. `m` — number of rows; `n` — number of columns.
    Output. The number of unique paths (an `int`).
    Example. `m=3, n=2` → `3`. `m=3, n=7` → `28`.
    """
    raise NotImplementedError


def max_sub_array(nums: List[int]) -> int:
    """Maximum Subarray — LC 53 · Medium
    Task. Find the contiguous stretch of numbers (a subarray with at least one element) that has the
        largest sum.
    Input. `nums` — a non-empty list of integers (may include negatives).
    Output. The largest sum (an `int`), not the subarray.
    Example. `[-2,1,-3,4,-1,2,1,-5,4]` → `6` (the stretch `[4,-1,2,1]`).
    Edge cases. all negative → the largest single element (initialise `best` with `nums[0]`, not 0).
    """
    raise NotImplementedError


def can_jump(nums: List[int]) -> bool:
    """Jump Game — LC 55 · Medium
    Task. You start at index 0. `nums[i]` is the farthest you can jump forward from index i (shorter
        jumps are fine too). Can you reach the last index?
    Input. `nums` — a list of non-negative integers.
    Output. `True` if you can reach the last index, otherwise `False`.
    Example. `[2,3,1,1,4]` → `True`. `[3,2,1,0,4]` → `False` (you always end up stuck on the 0).
    """
    raise NotImplementedError


def coin_change(coins: List[int], amount: int) -> int:
    """Coin Change — LC 322 · Medium
    Task. You have unlimited coins of each denomination in `coins`. Find the fewest coins that add
        up to exactly `amount`.
    Input. `coins` — a list of positive integers (coin values); `amount` — the target sum (0 or
        more).
    Output. The minimum number of coins (an `int`), or `-1` if the amount cannot be made. `0` coins
        for amount 0.
    Example. `coins=[1,2,5], amount=11` → `3` (5 + 5 + 1). `coins=[2], amount=3` → `-1`.
    """
    raise NotImplementedError


def length_of_lis(nums: List[int]) -> int:
    """Longest Increasing Subsequence — LC 300 · Medium
    Task. A subsequence keeps the original order but may skip elements. Find the longest subsequence
        in which every number is strictly bigger than the one before it.
    Input. `nums` — a list of integers.
    Output. The LENGTH of the longest strictly increasing subsequence (an `int`).
    Example. `[10,9,2,5,3,7,101,18]` → `4` (for example 2, 3, 7, 18).
    Edge cases. all equal → 1 (strictly increasing!).
    """
    raise NotImplementedError


def longest_common_subsequence(text1: str, text2: str) -> int:
    """Longest Common Subsequence — LC 1143 · Medium
    Task. A subsequence keeps the order of letters but may skip letters. Find the longest
        subsequence that appears in BOTH strings.
    Input. `text1`, `text2` — two strings.
    Output. The LENGTH of the longest common subsequence (an `int`), `0` if there is none.
    Example. `"abcde"` and `"ace"` → `3` (the common subsequence `"ace"`).
    """
    raise NotImplementedError


if __name__ == "__main__":
    run(
        T("fibonacci", fib, [((2,),1),((3,),2),((4,),3),((0,),0),((1,),1),((30,),832040)]),
        T("climbing_stairs", climb_stairs, [((2,),2),((3,),3),((1,),1),((5,),8),((45,),1836311903)]),
        T("min_cost_climbing", min_cost_climbing_stairs, [(([10,15,20],),15),(([1,100,1,1,1,100,1,1,100,1],),6),(([0,0],),0),(([5,5],),5)]),
        T("house_robber", rob, [(([1,2,3,1],),4),(([2,7,9,3,1],),12),(([5],),5),(([2,1,1,2],),4),(([0],),0)]),
        T("unique_paths", unique_paths, [((3,7),28),((3,2),3),((1,1),1),((3,3),6),((23,12),193536720)]),
        T("max_subarray", max_sub_array, [(([-2,1,-3,4,-1,2,1,-5,4],),6),(([1],),1),(([5,4,-1,7,8],),23),(([-3,-2,-1],),-1)]),
        T("jump_game", can_jump, [(([2,3,1,1,4],),True),(([3,2,1,0,4],),False),(([0],),True),(([0,1],),False),(([2,0,0],),True)]),
        T("coin_change", coin_change, [(([1,2,5],11),3),(([2],3),-1),(([1],0),0),(([186,419,83,408],6249),20),(([1,3,4],6),2)]),
        T("longest_increasing_subsequence", length_of_lis, [(([10,9,2,5,3,7,101,18],),4),(([0,1,0,3,2,3],),4),(([7,7,7,7],),1),(([1],),1),(([4,10,4,3,8,9],),3)]),
        T("longest_common_subsequence", longest_common_subsequence, [(("abcde","ace"),3),(("abc","abc"),3),(("abc","def"),0),(("bl","yby"),1),(("oxcpqrsvwf","shmtulqrypy"),2)]),
    )

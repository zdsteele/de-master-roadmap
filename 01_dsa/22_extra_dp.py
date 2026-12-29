"""22 Extra Dynamic Programming  (9 problems)
From a public 150-question interview list: the ones the earlier files did not have.
"""
from typing import List
from harness import run, T


def knapsack(weights: List[int], values: List[int], capacity: int) -> int:
    """0/1 Knapsack · Medium
    Task. Choose items (each at most once) with total weight <= capacity and the largest total
        value. Return that value.
    Input. `weights` and `values`, lists where position i describes item i; `capacity`, the most
        weight you can carry.
    Output. An integer: the best total value.
    Example. weights [1,3,4,5], values [1,4,5,7], capacity 7 → 9
    """
    raise NotImplementedError


def word_break(s: str, word_dict: List[str]) -> bool:
    """Word Break — LC 139 · Medium
    Task. Can s be split into a sequence of words from word_dict? Words may be reused.
    Input. `s`, a string; `word_dict`, a list of allowed words.
    Output. `True` or `False`.
    Example. 'applepenapple', ['apple','pen'] → True
    """
    raise NotImplementedError


def num_decodings(s: str) -> int:
    """Decode Ways — LC 91 · Medium
    Task. '1'..'26' stand for A..Z. In how many ways can the digit string s be decoded?
    Input. `s`, a string of digits.
    Output. An integer: the number of ways (0 if it cannot be decoded).
    Example. '226' → 3
    """
    raise NotImplementedError


def unique_paths_with_obstacles(obstacle_grid: List[List[int]]) -> int:
    """Unique Paths II — LC 63 · Medium
    Task. Moving only right or down from top-left to bottom-right, count the paths that avoid cells
        holding 1.
    Input. `obstacle_grid`, a list of rows where 1 is blocked and 0 is open.
    Output. An integer: the number of paths.
    Example. [[0,0,0],[0,1,0],[0,0,0]] → 2
    """
    raise NotImplementedError


def min_cost_to_cut(n: int, cuts: List[int]) -> int:
    """Minimum Cost to Cut a Stick (Rod Cutting) — LC 1547 · Hard
    Task. A stick of length n must be cut at every position in cuts, in any order. Each cut costs
        the length of the piece being cut. Return the smallest total cost.
    Input. `n`, the stick's length; `cuts`, a list of positions to cut at.
    Output. An integer: the smallest total cost.
    Example. 7, [1,3,4,5] → 16
    """
    raise NotImplementedError


def subset_sum(nums: List[int], target: int) -> bool:
    """Subset Sum · Medium
    Task. Can some of the non-negative numbers (each used at most once) add up to exactly target?
    Input. `nums`, a list of non-negative integers; `target`, the sum to reach.
    Output. `True` or `False`.
    Example. [3,34,4,12,5,2], 9 → True
    """
    raise NotImplementedError


def count_ways(n: int) -> int:
    """Count Ways to Cover a Distance · Easy
    Task. Using steps of length 1, 2 or 3, in how many ordered ways can you cover distance n?
    Input. `n`, the distance (0 or more).
    Output. An integer: the number of ways.
    Example. 3 → 4
    """
    raise NotImplementedError


def min_path_sum(grid: List[List[int]]) -> int:
    """Minimum Path Sum — LC 64 · Medium
    Task. Moving only right or down from top-left to bottom-right, return the smallest sum of the
        cells on the path.
    Input. `grid`, a list of rows of non-negative numbers.
    Output. An integer: the smallest path sum.
    Example. [[1,3,1],[1,5,1],[4,2,1]] → 7
    """
    raise NotImplementedError


def change(amount: int, coins: List[int]) -> int:
    """Coin Change II — LC 518 · Medium
    Task. Count the combinations of coins (unlimited of each, order does not matter) that add up to
        amount.
    Input. `amount`, the total to make; `coins`, a list of coin values.
    Output. An integer: the number of combinations.
    Example. 5, [1,2,5] → 4
    """
    raise NotImplementedError


# ---------------------------------------------------------------- tests (the expected answers are written out, so nothing here solves a problem)
if __name__ == "__main__":
    run(
        T("knapsack", knapsack, [
            (([1, 3, 4, 5], [1, 4, 5, 7], 7), 9),
            (([4, 5, 1], [1, 2, 3], 4), 3),
            (([5], [10], 4), 0),
            (([3, 7, 1], [3, 18, 4], 11), 25),
            (([1, 4, 1, 2, 7], [14, 3, 8, 3, 18], 13), 43),
            (([2], [8], 1), 0),
            (([7, 1, 4, 1, 3], [10, 14, 5, 18, 4], 9), 42),
            (([3, 2, 4, 6, 2], [18, 3, 19, 2, 20], 6), 39),
            (([7, 6, 8, 8], [12, 10, 8, 6], 7), 12),
            (([5], [17], 15), 17),
            (([8, 5, 2], [4, 17, 14], 5), 17),
            (([6, 3, 8, 7, 1, 2, 6], [11, 12, 20, 16, 19, 15, 3], 2), 19),
            (([8, 2, 1], [10, 19, 15], 9), 34),
            (([7, 6, 1, 8, 6, 3], [20, 4, 16, 2, 7, 10], 4), 26),
            (([4, 7, 7, 8, 2, 3], [15, 13, 18, 9, 5, 14], 8), 29),
            (([7, 6, 7, 4, 3, 2], [6, 5, 8, 8, 1, 16], 5), 17),
            (([5, 1, 3], [14, 18, 12], 10), 44),
            (([1, 8], [18, 13], 12), 31),
            (([7, 2, 8, 7], [2, 7, 3, 7], 14), 14),
            (([2, 6], [20, 2], 3), 20),
            (([3], [18], 3), 18),
            (([1, 2, 4], [20, 13, 5], 8), 38),
            (([6, 8, 2], [4, 16, 15], 15), 31),
            (([5, 2, 3, 2], [11, 9, 16, 6], 0), 0),
            (([6, 3], [18, 1], 9), 19),
            (([2, 5, 6, 3, 6, 4], [18, 18, 17, 11, 8, 20], 6), 38),
            (([4, 7, 4, 4, 8, 6, 1], [1, 9, 16, 9, 7, 20, 12], 14), 48),
            (([6, 6, 2, 4, 2, 4, 8], [7, 11, 7, 16, 20, 20, 1], 15), 63),
            (([6, 2, 2, 7, 4, 8], [6, 14, 11, 3, 13, 15], 12), 40),
            (([2, 3, 3, 3, 1, 3], [19, 15, 5, 20, 20, 16], 11), 75),
            (([3, 1], [1, 4], 4), 5),
            (([4, 4, 1, 5], [7, 10, 17, 8], 10), 35),
            (([7, 3, 1], [12, 15, 19], 13), 46)]),
        T("word_break", word_break, [
            (('leetcode', ['leet', 'code']), True),
            (('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']), False),
            (('aaaaaaa', ['aaaa', 'aaa']), True),
            (('abaaab', ['aaa']), False),
            (('baaabaa', ['a', 'aba']), False),
            (('abbaabaaa', ['bbb', 'a', 'aab']), False),
            (('bbaaaabb', ['bba', 'b']), False),
            (('bba', ['bbb']), False),
            (('baabbaab', ['b', 'aa', 'bb']), True),
            (('aabbb', ['b']), False),
            (('babbbbb', ['a']), False),
            (('aaba', ['a', 'aa', 'bb']), False),
            (('bbbbabba', ['a', 'aa']), False),
            (('aaaaab', ['a']), False),
            (('abbbbaa', ['b', 'bba', 'aa', 'bb']), False),
            (('aabaababb', ['ab', 'aaa']), False),
            (('aabbaab', ['ab', 'bb', 'a']), True),
            (('abababba', ['ab']), False),
            (('bba', ['bab', 'ba', 'aaa', 'a']), False),
            (('aaaaaa', ['a', 'b', 'abb']), True),
            (('baabbbaaa', ['a', 'b', 'aab']), True),
            (('baaaabaab', ['b']), False),
            (('abbbab', ['ab', 'b']), True),
            (('baabaaba', ['b', 'bab']), False),
            (('abba', ['bbb', 'b']), False),
            (('bbab', ['bb']), False),
            (('b', ['a', 'b', 'baa']), True),
            (('aabab', ['ab', 'a', 'bab']), True),
            (('abaabaa', ['ab']), False),
            (('b', ['aa', 'b', 'aaa']), True),
            (('abbab', ['a', 'b']), True),
            (('bababbbba', ['ba', 'aa']), False),
            (('aab', ['a', 'b', 'bab']), True)]),
        T("num_decodings", num_decodings, [
            (('12',), 2),
            (('226',), 3),
            (('06',), 0),
            (('10',), 1),
            (('100',), 0),
            (('120070',), 0),
            (('707100',), 0),
            (('2010720',), 1),
            (('0170772010',), 0),
            (('122170727',), 0),
            (('077',), 0),
            (('2070',), 0),
            (('0712722272',), 0),
            (('211107',), 3),
            (('72222',), 5),
            (('0072121220',), 0),
            (('77',), 1),
            (('227272',), 2),
            (('02',), 0),
            (('00272222',), 0),
            (('2',), 1),
            (('170201',), 0),
            (('11222',), 8),
            (('12',), 2),
            (('7212722',), 6),
            (('211011',), 4),
            (('1027',), 1),
            (('220',), 1),
            (('272',), 1),
            (('7217702722',), 0),
            (('2022010',), 1),
            (('2102',), 1),
            (('0007170270',), 0),
            (('17',), 2),
            (('1227220',), 3)]),
        T("unique_paths_with_obstacles", unique_paths_with_obstacles, [
            (([[0, 0, 0], [0, 1, 0], [0, 0, 0]],), 2),
            (([[0, 1], [0, 0]],), 1),
            (([[1]],), 0),
            (([[0, 1, 0], [1, 0, 0]],), 0),
            (([[1, 0]],), 0),
            (([[0, 1]],), 0),
            (([[0], [0]],), 1),
            (([[1], [0], [0], [1]],), 0),
            (([[0, 0, 0, 0], [1, 0, 1, 1]],), 0),
            (([[0]],), 1),
            (([[0, 0, 0, 0], [0, 1, 0, 1], [0, 0, 0, 0], [0, 1, 0, 1]],), 0),
            (([[0, 0, 0], [1, 0, 0]],), 2),
            (([[0, 0, 0], [0, 0, 0], [0, 0, 1]],), 0),
            (([[0, 0, 0], [1, 0, 1], [1, 1, 0], [1, 0, 0]],), 0),
            (([[1, 0, 0, 1]],), 0),
            (([[0, 0, 0, 0], [0, 1, 1, 0], [1, 0, 1, 0]],), 1),
            (([[0, 0], [0, 1], [0, 0], [0, 0]],), 2),
            (([[0, 0, 0, 0], [1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0]],), 2),
            (([[0, 0, 0, 0], [1, 0, 0, 0]],), 3),
            (([[1, 0, 0]],), 0),
            (([[0, 0, 0, 0], [0, 0, 0, 0]],), 4),
            (([[0], [0], [0]],), 1),
            (([[0, 0], [0, 0], [1, 0]],), 2),
            (([[1, 0, 0, 0], [0, 0, 1, 0]],), 0),
            (([[0, 0, 0], [0, 1, 1], [0, 0, 0], [0, 0, 1]],), 0),
            (([[0, 1, 0]],), 0),
            (([[0, 0], [0, 1], [0, 0], [0, 0]],), 2),
            (([[1], [1]],), 0),
            (([[0, 1], [0, 0], [0, 0], [0, 1]],), 0),
            (([[0]],), 1),
            (([[0, 1], [0, 1], [0, 0], [0, 0]],), 2),
            (([[1, 0, 0, 0], [0, 0, 0, 0]],), 0),
            (([[0, 1], [0, 1]],), 0)]),
        T("min_cost_to_cut", min_cost_to_cut, [
            ((7, [1, 3, 4, 5]), 16),
            ((9, [5, 6, 1, 4, 2]), 22),
            ((2, [1]), 2),
            ((12, [7, 1]), 19),
            ((4, [1, 2, 3]), 8),
            ((18, [2, 3]), 21),
            ((15, [2, 4, 14, 9]), 34),
            ((15, [14]), 15),
            ((20, [8]), 20),
            ((20, [19]), 20),
            ((20, [2, 8, 19, 5]), 45),
            ((11, [3, 9, 2, 5]), 25),
            ((11, [3, 2, 4, 10, 1]), 26),
            ((19, [3, 2, 7, 8, 11, 9]), 46),
            ((15, [8, 10, 14]), 27),
            ((13, [4, 3, 12]), 26),
            ((4, [2, 3, 1]), 8),
            ((16, [10, 2, 14]), 32),
            ((18, [6, 11, 3, 8]), 40),
            ((15, [11]), 15),
            ((4, [3, 2, 1]), 8),
            ((13, [8, 10, 12, 2, 9]), 31),
            ((10, [2, 1, 6, 7]), 22),
            ((11, [10, 8, 5, 6, 4, 3]), 30),
            ((2, [1]), 2),
            ((7, [1, 4, 6, 5, 2]), 18),
            ((6, [4, 5]), 8),
            ((17, [6]), 17),
            ((16, [9, 5, 3, 7]), 34),
            ((19, [14, 12, 13]), 28),
            ((9, [2, 8]), 16),
            ((6, [2, 1]), 8),
            ((17, [6, 5, 15, 1, 3]), 40)]),
        T("subset_sum", subset_sum, [
            (([3, 34, 4, 12, 5, 2], 9), True),
            (([3, 34, 4], 30), False),
            (([1], 0), True),
            (([2, 6, 10, 0, 1, 8], 3), True),
            (([9, 0, 8, 3, 0, 1], 13), True),
            (([1, 3, 1, 8, 6, 0, 9], 3), True),
            (([10, 10, 9, 0], 18), False),
            (([0, 3, 0, 8, 2, 4, 6], 4), True),
            (([9, 4], 17), False),
            (([1, 9, 9], 20), False),
            (([5, 1, 8, 11], 2), False),
            (([9], 6), False),
            (([10, 8, 6, 12, 5, 7, 9, 7], 11), True),
            (([3, 12, 2, 11, 12], 7), False),
            (([9, 4], 16), False),
            (([5, 11, 7, 4, 9, 1, 1, 8], 13), True),
            (([12, 5, 2], 29), False),
            (([6, 0, 10, 1, 12, 8, 9, 12], 28), True),
            (([5, 11, 5, 9, 7, 9], 25), True),
            (([1, 1, 4, 7, 11, 10, 1, 0], 23), True),
            (([10, 9, 10, 7, 4], 22), False),
            (([10, 5, 0, 7, 5, 2, 9], 3), False),
            (([0, 3, 12, 4, 2, 11, 3, 6], 12), True),
            (([1, 2, 7, 6, 8, 4, 2, 6], 27), True),
            (([11, 6, 5, 10, 6], 30), False),
            (([2, 1, 2, 2], 7), True),
            (([0, 7, 9, 2], 8), False),
            (([0, 2, 6, 8, 5], 19), True),
            (([2, 11, 8, 9, 10, 10], 23), True),
            (([7], 28), False),
            (([6, 6, 6, 1, 7, 10, 6], 1), True),
            (([1, 3, 7, 2], 3), True),
            (([9, 0, 1, 0, 9, 2], 17), False)]),
        T("count_ways", count_ways, [
            ((0,), 1),
            ((1,), 1),
            ((3,), 4),
            ((4,), 7),
            ((5,), 13),
            ((10,), 274),
            ((30,), 53798080),
            ((4,), 7),
            ((12,), 927),
            ((20,), 121415),
            ((1,), 1),
            ((2,), 2),
            ((26,), 4700770),
            ((17,), 19513),
            ((3,), 4),
            ((11,), 504),
            ((18,), 35890),
            ((1,), 1),
            ((29,), 29249425),
            ((16,), 10609),
            ((6,), 24),
            ((1,), 1),
            ((2,), 2),
            ((13,), 1705),
            ((13,), 1705),
            ((2,), 2),
            ((7,), 44),
            ((2,), 2),
            ((17,), 19513),
            ((13,), 1705),
            ((1,), 1),
            ((26,), 4700770),
            ((18,), 35890),
            ((3,), 4),
            ((30,), 53798080)]),
        T("min_path_sum", min_path_sum, [
            (([[1, 3, 1], [1, 5, 1], [4, 2, 1]],), 7),
            (([[1, 2, 3], [4, 5, 6]],), 12),
            (([[5]],), 5),
            (([[6, 0], [1, 8], [1, 5]],), 13),
            (([[0, 1]],), 1),
            (([[1, 3, 1, 8], [6, 0, 9, 1], [3, 9, 0, 9], [9, 6, 0, 3]],), 16),
            (([[4, 6]],), 10),
            (([[9], [4]],), 13),
            (([[9], [9]],), 18),
            (([[1, 8, 1], [9, 0, 9]],), 18),
            (([[8, 6, 5, 7], [9, 7, 5, 4]],), 28),
            (([[3, 1], [9, 4]],), 8),
            (([[7, 4, 9], [1, 1, 8], [6, 2, 5], [2, 7, 6]],), 22),
            (([[8]],), 8),
            (([[5, 9, 7], [9, 7, 1], [1, 4, 7]],), 26),
            (([[4]],), 4),
            (([[6, 5, 0], [7, 5, 2], [9, 1, 7], [0, 3, 4]],), 24),
            (([[6, 6], [7, 1]],), 13),
            (([[6, 8, 4, 2], [6, 8, 4, 6]],), 26),
            (([[3, 2, 1, 2], [2, 3, 3, 0], [7, 9, 2, 4]],), 12),
            (([[2], [6], [8]],), 16),
            (([[2, 8, 9], [0, 7, 8], [6, 6, 6]],), 20),
            (([[7], [6], [0], [3]],), 16),
            (([[7, 2]],), 9),
            (([[9, 0, 1]],), 10),
            (([[8, 1]],), 9),
            (([[1], [3], [9]],), 13),
            (([[4, 5], [9, 5], [7, 1], [1, 7]],), 22),
            (([[7, 4, 1, 2], [1, 5, 4, 7], [2, 8, 0, 3], [8, 5, 2, 8]],), 26),
            (([[1, 4, 8]],), 13),
            (([[5, 3], [8, 8], [8, 5]],), 21),
            (([[3, 6], [3, 3]],), 9),
            (([[0, 0, 4], [7, 4, 3], [9, 5, 7], [5, 5, 1]],), 15)]),
        T("change", change, [
            ((5, [1, 2, 5]), 4),
            ((3, [2]), 0),
            ((10, [10]), 1),
            ((0, [7]), 1),
            ((10, [7, 1]), 2),
            ((2, [6]), 0),
            ((18, [9]), 1),
            ((6, [2]), 1),
            ((13, [2, 4, 1, 5]), 27),
            ((13, [2]), 0),
            ((7, [7]), 1),
            ((1, [1, 3]), 1),
            ((9, [3, 2, 5, 9]), 4),
            ((17, [2, 4]), 0),
            ((11, [9]), 0),
            ((22, [1]), 1),
            ((19, [8, 7]), 0),
            ((24, [8, 9, 3]), 4),
            ((9, [3, 4]), 1),
            ((2, [9, 8, 3]), 0),
            ((23, [5, 2, 1, 9]), 56),
            ((13, [6, 3]), 0),
            ((15, [1, 2, 7, 5]), 26),
            ((18, [6, 9, 5]), 2),
            ((15, [2, 9, 3, 4]), 10),
            ((22, [1]), 1),
            ((23, [8, 5, 6]), 2),
            ((12, [1, 8, 3]), 7),
            ((5, [8]), 0),
            ((1, [5, 3]), 0),
            ((23, [7, 9]), 1),
            ((15, [3]), 1),
            ((14, [9, 5, 2, 4]), 7),
            ((17, [7, 6, 8]), 0)]),
    )
